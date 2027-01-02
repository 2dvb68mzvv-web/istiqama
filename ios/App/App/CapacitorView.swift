import SwiftUI
import Capacitor
import WebKit

/// Contrôleur Capacitor de l'app : enregistre les plugins propres à Istiqama.
class IstiqamaBridgeViewController: CAPBridgeViewController {
    override open func capacitorDidLoad() {
        bridge?.registerPluginInstance(WidgetBridgePlugin())
        // L'app est faite pour l'écran du téléphone : pas de zoom (pincement ou double toucher).
        if let scroll = webView?.scrollView {
            scroll.minimumZoomScale = 1
            scroll.maximumZoomScale = 1
            scroll.bouncesZoom = false
        }
    }
}

public struct CapacitorView: UIViewControllerRepresentable {
    public func makeUIViewController(context: Context) -> CAPBridgeViewController {
        IstiqamaBridgeViewController()
    }

    public func updateUIViewController(_ vc: CAPBridgeViewController, context: Context) {}
}
