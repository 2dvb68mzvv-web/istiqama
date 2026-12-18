import Foundation
import Capacitor
import WidgetKit

/// Plugin local : reçoit le bilan calculé par l'app web (native.js → WidgetBridge.setSummary)
/// et le dépose dans l'App Group partagé avec l'extension widget, puis rafraîchit les widgets.
@objc(WidgetBridgePlugin)
public class WidgetBridgePlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "WidgetBridgePlugin"
    public let jsName = "WidgetBridge"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "setSummary", returnType: CAPPluginReturnPromise)
    ]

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
}
