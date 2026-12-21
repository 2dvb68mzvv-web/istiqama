import Foundation
import Capacitor
import WidgetKit
import StoreKit
import UIKit

/// Plugin local : reçoit le bilan calculé par l'app web (native.js → WidgetBridge.setSummary)
/// et le dépose dans l'App Group partagé avec l'extension widget, puis rafraîchit les widgets.
@objc(WidgetBridgePlugin)
public class WidgetBridgePlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "WidgetBridgePlugin"
    public let jsName = "WidgetBridge"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "setSummary", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "requestReview", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "openStorePage", returnType: CAPPluginReturnPromise)
    ]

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
}
