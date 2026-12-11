import Cocoa
import AVFoundation
import Carbon

final class BlurtRecorderApp: NSObject, NSApplicationDelegate, AVAudioRecorderDelegate {
    private var statusItem: NSStatusItem!
    private var toggleMenuItem: NSMenuItem!
    private var lastSavedMenuItem: NSMenuItem!
    private var recorder: AVAudioRecorder?
    private var isRecordingState = false
    private var timer: Timer?
    private var startTime: Date?
    private var currentFileURL: URL?
    private var hotKeyRef: EventHotKeyRef?
    private var eventHandlerRef: EventHandlerRef?
    private var lastToggleTime: Date = .distantPast

    private let blurtsDir = URL(fileURLWithPath: "/Users/sky/Desktop/antigravity/claude/school lectures/study prompts/blurts", isDirectory: true)
    private let logURL = URL(fileURLWithPath: "/tmp/blurtrecorder.log")

    private func log(_ msg: String) {
        let line = "[\(ISO8601DateFormatter().string(from: Date()))] \(msg)\n"
        if let data = line.data(using: .utf8) {
            if FileManager.default.fileExists(atPath: logURL.path),
               let handle = try? FileHandle(forWritingTo: logURL) {
                handle.seekToEndOfFile()
                handle.write(data)
                try? handle.close()
            } else {
                try? data.write(to: logURL)
            }
        }
    }

    func applicationDidFinishLaunching(_ notification: Notification) {
        NSApp.setActivationPolicy(.accessory)
        log("Launched BlurtRecorder (pid=\(ProcessInfo.processInfo.processIdentifier))")
        setupMenuBar()
        registerGlobalHotKey()
    }

    private func setupMenuBar() {
        statusItem = NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)
        statusItem.button?.title = "🎙️"
        statusItem.button?.toolTip = "BlurtRecorder (⌃⌥R to start/stop)"

        let menu = NSMenu()

        toggleMenuItem = NSMenuItem(title: "Start Blurt Recording (⌃⌥R)", action: #selector(toggleRecording), keyEquivalent: "")
        toggleMenuItem.target = self
        menu.addItem(toggleMenuItem)

        lastSavedMenuItem = NSMenuItem(title: "No recordings yet", action: nil, keyEquivalent: "")
        lastSavedMenuItem.isEnabled = false
        menu.addItem(lastSavedMenuItem)

        menu.addItem(NSMenuItem.separator())

        let openFolderItem = NSMenuItem(title: "Open Blurts Folder", action: #selector(openBlurtsFolder), keyEquivalent: "")
        openFolderItem.target = self
        menu.addItem(openFolderItem)

        menu.addItem(NSMenuItem.separator())

        let quitItem = NSMenuItem(title: "Quit BlurtRecorder", action: #selector(quitApp), keyEquivalent: "q")
        quitItem.target = self
        menu.addItem(quitItem)

        statusItem.menu = menu
    }

    private func registerGlobalHotKey() {
        var eventType = EventTypeSpec(eventClass: OSType(kEventClassKeyboard), eventKind: UInt32(kEventHotKeyPressed))
        let selfPtr = UnsafeMutableRawPointer(Unmanaged.passUnretained(self).toOpaque())

        let installStatus = InstallEventHandler(GetEventDispatcherTarget(), { _, _, userData in
            guard let userData = userData else { return noErr }
            let app = Unmanaged<BlurtRecorderApp>.fromOpaque(userData).takeUnretainedValue()
            DispatchQueue.main.async {
                app.log("Hotkey ⌃⌥R pressed")
                app.toggleRecording()
            }
            return noErr
        }, 1, &eventType, selfPtr, &eventHandlerRef)

        let hotKeyID = EventHotKeyID(signature: OSType(0x424C5254), id: 1) // 'BLRT'
        // Control + Option + R (kVK_ANSI_R = 15) — never types a character or clashes with KeyMagic
        let regStatus = RegisterEventHotKey(
            UInt32(kVK_ANSI_R),
            UInt32(controlKey | optionKey),
            hotKeyID,
            GetEventDispatcherTarget(),
            0,
            &hotKeyRef
        )
        log("HotKey installStatus=\(installStatus) regStatus=\(regStatus)")
    }

    @objc private func toggleRecording() {
        let now = Date()
        if now.timeIntervalSince(lastToggleTime) < 0.35 {
            log("Debounced duplicate toggle")
            return
        }
        lastToggleTime = now

        if isRecordingState || recorder?.isRecording == true {
            stopRecording()
        } else {
            requestMicAndStart()
        }
    }

    private func requestMicAndStart() {
        switch AVCaptureDevice.authorizationStatus(for: .audio) {
        case .authorized:
            startRecording()
        case .notDetermined:
            AVCaptureDevice.requestAccess(for: .audio) { [weak self] granted in
                DispatchQueue.main.async {
                    if granted {
                        self?.startRecording()
                    } else {
                        self?.log("Mic permission denied")
                        self?.showAlert("Microphone access denied. Enable BlurtRecorder in System Settings > Privacy & Security > Microphone.")
                    }
                }
            }
        default:
            log("Mic permission blocked")
            showAlert("Microphone access is blocked. Enable BlurtRecorder in System Settings > Privacy & Security > Microphone.")
        }
    }

    private func startRecording() {
        do {
            try FileManager.default.createDirectory(at: blurtsDir, withIntermediateDirectories: true)

            let formatter = DateFormatter()
            formatter.dateFormat = "yyyy-MM-dd_HHmmss"
            let filename = "blurt_\(formatter.string(from: Date())).m4a"
            let fileURL = blurtsDir.appendingPathComponent(filename)

            let settings: [String: Any] = [
                AVFormatIDKey: Int(kAudioFormatMPEG4AAC),
                AVSampleRateKey: 44100.0,
                AVNumberOfChannelsKey: 1,
                AVEncoderAudioQualityKey: AVAudioQuality.high.rawValue,
                AVEncoderBitRateKey: 64000
            ]

            let rec = try AVAudioRecorder(url: fileURL, settings: settings)
            rec.delegate = self
            rec.prepareToRecord()

            guard rec.record() else {
                log("AVAudioRecorder.record() returned false")
                showAlert("Failed to start recording.")
                return
            }

            recorder = rec
            isRecordingState = true
            currentFileURL = fileURL
            startTime = Date()
            log("Started recording -> \(filename)")

            NSSound(named: "Tink")?.play()
            toggleMenuItem.title = "Stop & Save Recording (⌃⌥R)"
            statusItem.button?.title = "🔴 00:00"

            timer?.invalidate()
            timer = Timer.scheduledTimer(withTimeInterval: 1.0, repeats: true) { [weak self] _ in
                self?.updateElapsedTime()
            }
        } catch {
            log("Start error: \(error.localizedDescription)")
            showAlert("Could not start recording: \(error.localizedDescription)")
        }
    }

    private func stopRecording() {
        timer?.invalidate()
        timer = nil

        let elapsed = Int(Date().timeIntervalSince(startTime ?? Date()))
        recorder?.stop()
        recorder = nil
        isRecordingState = false

        NSSound(named: "Glass")?.play()
        statusItem.button?.title = "🎙️"
        toggleMenuItem.title = "Start Blurt Recording (⌃⌥R)"

        if let url = currentFileURL {
            let mins = elapsed / 60
            let secs = elapsed % 60
            let dur = String(format: "%d:%02d", mins, secs)
            lastSavedMenuItem.title = "Saved: \(url.lastPathComponent) (\(dur))"
            log("Stopped & saved -> \(url.lastPathComponent) (\(dur))")
            sendNotification(title: "Blurt Saved (\(dur))", body: "\(url.lastPathComponent) — type 'grade' in Gemini")
        }
    }

    private func updateElapsedTime() {
        guard let start = startTime else { return }
        let elapsed = Int(Date().timeIntervalSince(start))
        let mins = elapsed / 60
        let secs = elapsed % 60
        statusItem.button?.title = String(format: "🔴 %02d:%02d", mins, secs)
    }

    private func sendNotification(title: String, body: String) {
        let escapedTitle = title.replacingOccurrences(of: "\"", with: "\\\"")
        let escapedBody = body.replacingOccurrences(of: "\"", with: "\\\"")
        let script = "display notification \"\(escapedBody)\" with title \"\(escapedTitle)\""
        let proc = Process()
        proc.executableURL = URL(fileURLWithPath: "/usr/bin/osascript")
        proc.arguments = ["-e", script]
        try? proc.run()
    }

    private func showAlert(_ message: String) {
        let alert = NSAlert()
        alert.messageText = "BlurtRecorder"
        alert.informativeText = message
        alert.alertStyle = .warning
        alert.runModal()
    }

    @objc private func openBlurtsFolder() {
        try? FileManager.default.createDirectory(at: blurtsDir, withIntermediateDirectories: true)
        NSWorkspace.shared.open(blurtsDir)
    }

    @objc private func quitApp() {
        if isRecordingState || recorder?.isRecording == true {
            stopRecording()
        }
        NSApp.terminate(nil)
    }
}

let running = NSRunningApplication.runningApplications(withBundleIdentifier: Bundle.main.bundleIdentifier ?? "com.sky.blurtrecorder")
if running.count > 1 {
    exit(0)
}

let app = NSApplication.shared
let delegate = BlurtRecorderApp()
app.delegate = delegate
app.run()
