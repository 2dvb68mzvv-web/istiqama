import Foundation
import Capacitor
import WidgetKit
import StoreKit
import UIKit
import MessageUI

/// Plugin local : reçoit le bilan calculé par l'app web (native.js → WidgetBridge.setSummary)
/// et le dépose dans l'App Group partagé avec l'extension widget, puis rafraîchit les widgets.
@objc(WidgetBridgePlugin)
public class WidgetBridgePlugin: CAPPlugin, CAPBridgedPlugin, MFMessageComposeViewControllerDelegate {
    public let identifier = "WidgetBridgePlugin"
    public let jsName = "WidgetBridge"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "setSummary", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "requestReview", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "openStorePage", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "shareTargets", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "shareSnapchat", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "shareWhatsApp", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "shareMessages", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "shareSheet", returnType: CAPPluginReturnPromise)
    ]

    static let storeURL = "https://apps.apple.com/app/id6849672504"
    /// Client ID Snap Kit (portail développeur Snapchat, app « Istiqama »), lus dans Info.plist.
    /// - Build TestFlight : identifiant Staging (marche pour les comptes testeurs déclarés sur le portail).
    /// - Build App Store : identifiant Production, seulement quand SnapProductionReady vaut true
    ///   (à passer à true une fois l'app validée par Snap). Sinon vide : l'app propose la liste de partage d'iOS.
    static var snapClientId: String {
        func plist(_ key: String) -> String { (Bundle.main.object(forInfoDictionaryKey: key) as? String ?? "").trimmingCharacters(in: .whitespaces) }
        if isTestFlight { return plist("SnapClientIdStaging") }
        let ready = Bundle.main.object(forInfoDictionaryKey: "SnapProductionReady") as? Bool ?? false
        return ready ? plist("SnapClientId") : ""
    }
    /// Vrai pour un build installé depuis TestFlight (reçu « sandbox »).
    static var isTestFlight: Bool { Bundle.main.appStoreReceiptURL?.lastPathComponent == "sandboxReceipt" }
    private var pendingMessageCall: CAPPluginCall?

    static let appStoreID = "6849672504"

    static let appGroup = "group.com.istiqama.quotidien"
    static let summaryKey = "istiqama.summary"

    @objc public func setSummary(_ call: CAPPluginCall) {
        guard let json = call.getString("json") else {
            call.reject("Paramètre json manquant")
            return
        }
        guard let defaults = UserDefaults(suiteName: WidgetBridgePlugin.appGroup) else {
            call.reject("App Group indisponible")
            return
        }
        defaults.set(json, forKey: WidgetBridgePlugin.summaryKey)
        WidgetCenter.shared.reloadAllTimelines()
        call.resolve()
    }

    /// Fenêtre officielle d'Apple « Vous aimez Istiqama ? ». iOS décide seul de l'afficher ou non
    /// (au plus 3 fois par an), donc l'appel peut ne rien montrer.
    @objc public func requestReview(_ call: CAPPluginCall) {
        Task { @MainActor in
            let scene = UIApplication.shared.connectedScenes
                .first { $0.activationState == .foregroundActive } as? UIWindowScene
            if let scene = scene {
                AppStore.requestReview(in: scene)
            }
            call.resolve()
        }
    }

    /// Ouvre la fiche App Store d'Istiqama, directement sur l'écran « Écrire un avis » si demandé.
    @objc public func openStorePage(_ call: CAPPluginCall) {
        let review = call.getBool("review") ?? false
        let link = "https://apps.apple.com/app/id\(WidgetBridgePlugin.appStoreID)" + (review ? "?action=write-review" : "")
        guard let url = URL(string: link) else { call.reject("Lien invalide"); return }
        Task { @MainActor in
            UIApplication.shared.open(url, options: [:], completionHandler: nil)
            call.resolve()
        }
    }

    // MARK: - Partage vers Snapchat, WhatsApp et Messages

    private func imageData(_ call: CAPPluginCall, jpeg: Bool) -> Data? {
        guard let uri = call.getString("uri"), let url = URL(string: uri) else { return nil }
        let path = url.isFileURL ? url.path : uri
        guard let image = UIImage(contentsOfFile: path) else { return nil }
        return jpeg ? image.jpegData(compressionQuality: 0.92) : image.pngData()
    }

    @objc public func shareTargets(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            let app = UIApplication.shared
            call.resolve([
                "snapchat": app.canOpenURL(URL(string: "snapchat://")!),
                "snapReady": !WidgetBridgePlugin.snapClientId.isEmpty,
                "whatsapp": app.canOpenURL(URL(string: "whatsapp://")!),
                "messages": MFMessageComposeViewController.canSendText(),
                "testflight": WidgetBridgePlugin.isTestFlight
            ])
        }
    }

    /// Creative Kit (sans SDK) : l'image plein écran et une légende, déposées dans le presse-papiers puis lues
    /// par Snapchat (écran d'aperçu, prêt à envoyer ou à mettre en story).
    /// Snap n'autorise pas les liens de téléchargement attachés au Snap : le lien de l'app (paramètre url) est mis
    /// en 2e élément du presse-papiers, pour que l'utilisateur puisse le coller lui-même avec l'outil trombone de Snapchat.
    @objc public func shareSnapchat(_ call: CAPPluginCall) {
        let clientId = WidgetBridgePlugin.snapClientId
        guard !clientId.isEmpty else { call.reject("Partage Snapchat pas encore activé", "NO_CLIENT_ID"); return }
        guard let data = imageData(call, jpeg: true) else { call.reject("Image introuvable"); return }
        var item: [String: Any] = [
            "com.snapchat.creativekit.clientID": clientId,
            "com.snapchat.creativekit.backgroundImage": data,
            "com.snapchat.creativekit.appName": "Istiqama"
        ]
        if let caption = call.getString("caption"), !caption.isEmpty { item["com.snapchat.creativekit.captionText"] = caption }
        var items: [[String: Any]] = [item]
        if let link = call.getString("url"), let url = URL(string: link) {
            items.append(["public.utf8-plain-text": link, "public.url": url])
        }
        DispatchQueue.main.async {
            UIPasteboard.general.setItems(items, options: [.expirationDate: Date().addingTimeInterval(5 * 60)])
            var comps = URLComponents(string: "snapchat://creativekit/preview/1")!
            comps.queryItems = [
                URLQueryItem(name: "checkcount", value: String(UIPasteboard.general.changeCount)),
                URLQueryItem(name: "clientId", value: clientId),
                URLQueryItem(name: "appDisplayName", value: "Istiqama")
            ]
            guard let url = comps.url, UIApplication.shared.canOpenURL(url) else { call.reject("Snapchat n’est pas installé", "NOT_INSTALLED"); return }
            UIApplication.shared.open(url, options: [:]) { ok in ok ? call.resolve() : call.reject("Snapchat n’a pas pu s’ouvrir") }
        }
    }

    /// Feuille de partage iOS avec des éléments choisis : l'image (UIImage) et/ou le lien (URL), plus un texte éventuel.
    /// mode « image-url » : image + lien ; mode « url » : lien seul (Snapchat l'attache alors au Snap, comme depuis Safari).
    @objc public func shareSheet(_ call: CAPPluginCall) {
        let mode = call.getString("mode") ?? "image-url"
        guard let link = URL(string: call.getString("url") ?? WidgetBridgePlugin.storeURL) else { call.reject("Lien invalide"); return }
        var items: [Any] = []
        if mode != "url" {
            guard let data = imageData(call, jpeg: false), let image = UIImage(data: data) else { call.reject("Image introuvable"); return }
            items.append(image)
        }
        items.append(link)
        if let text = call.getString("text"), !text.isEmpty { items.append(text) }
        DispatchQueue.main.async {
            guard let host = self.bridge?.viewController else { call.reject("Écran indisponible"); return }
            let sheet = UIActivityViewController(activityItems: items, applicationActivities: nil)
            sheet.excludedActivityTypes = [.assignToContact, .print, .addToReadingList, .openInIBooks, .markupAsPDF]
            if let pop = sheet.popoverPresentationController {
                pop.sourceView = host.view
                pop.sourceRect = CGRect(x: host.view.bounds.midX, y: host.view.bounds.maxY - 40, width: 1, height: 1)
                pop.permittedArrowDirections = []
            }
            sheet.completionWithItemsHandler = { type, completed, _, error in
                if let error = error { call.reject(error.localizedDescription); return }
                call.resolve(["completed": completed, "activity": type?.rawValue ?? ""])
            }
            host.present(sheet, animated: true)
        }
    }

    /// WhatsApp n'accepte pas d'image avec légende venant d'une autre app : on envoie le texte avec le lien,
    /// WhatsApp affiche alors l'aperçu de la fiche App Store (icône et nom d'Istiqama).
    @objc public func shareWhatsApp(_ call: CAPPluginCall) {
        let text = call.getString("text") ?? WidgetBridgePlugin.storeURL
        var comps = URLComponents(string: "whatsapp://send")!
        comps.queryItems = [URLQueryItem(name: "text", value: text)]
        DispatchQueue.main.async {
            guard let url = comps.url, UIApplication.shared.canOpenURL(url) else { call.reject("WhatsApp n’est pas installé", "NOT_INSTALLED"); return }
            UIApplication.shared.open(url, options: [:]) { ok in ok ? call.resolve() : call.reject("WhatsApp n’a pas pu s’ouvrir") }
        }
    }

    /// Messages : l'image en pièce jointe et le texte avec le lien.
    @objc public func shareMessages(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            guard MFMessageComposeViewController.canSendText() else { call.reject("Messages indisponible", "NOT_AVAILABLE"); return }
            let vc = MFMessageComposeViewController()
            vc.body = call.getString("text") ?? WidgetBridgePlugin.storeURL
            if MFMessageComposeViewController.canSendAttachments(), let data = self.imageData(call, jpeg: false) {
                vc.addAttachmentData(data, typeIdentifier: "public.png", filename: "hadith-du-jour.png")
            }
            vc.messageComposeDelegate = self
            self.pendingMessageCall = call
            self.bridge?.viewController?.present(vc, animated: true)
        }
    }

    public func messageComposeViewController(_ controller: MFMessageComposeViewController, didFinishWith result: MessageComposeResult) {
        controller.dismiss(animated: true)
        pendingMessageCall?.resolve(["sent": result == .sent])
        pendingMessageCall = nil
    }
}
