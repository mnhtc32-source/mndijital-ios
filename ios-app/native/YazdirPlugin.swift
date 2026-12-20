
// Yazdır / PDF: WKWebView window.print() desteklemez; iPhone'un yazdırma ekranı açılır (Android'deki Yazdir eklentisinin karşılığı).
@objc(YazdirPlugin)
public class YazdirPlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "YazdirPlugin"
    public let jsName = "Yazdir"
    public let pluginMethods: [CAPPluginMethod] = [CAPPluginMethod(name: "print", returnType: CAPPluginReturnPromise)]

    @objc func print(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            guard let view = self.bridge?.webView else { call.reject("Ekran hazır değil"); return }
            let info = UIPrintInfo(dictionary: nil)
            info.jobName = call.getString("title") ?? "MNDIJITAL"
            info.outputType = .general
            let pc = UIPrintInteractionController.shared
            pc.printInfo = info
            pc.printFormatter = view.viewPrintFormatter()
            let bitti: UIPrintInteractionController.CompletionHandler = { _, _, error in
                if let error = error { call.reject(error.localizedDescription) } else { call.resolve() }
            }
            if UIDevice.current.userInterfaceIdiom == .pad {
                pc.present(from: CGRect(x: view.bounds.midX, y: view.bounds.midY, width: 1, height: 1), in: view, animated: true, completionHandler: bitti)
            } else {
                pc.present(animated: true, completionHandler: bitti)
            }
        }
    }
}
