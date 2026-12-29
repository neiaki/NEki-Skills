# Desktop · D and H

Use the relevant [general rules](rules-fe.md) alongside section O. D covers native windows and hybrid hosts. H also requires the [web adapter](adapter-web.md). Test on the target toolkit and OS.

## O · Native desktop and hybrid hosts

- FE-141 [P0] D · Run the UI in the actual toolkit or shell. Check names, roles, values, actions and focus order in the OS accessibility tree, including custom controls. Screenshots or the DOM alone cannot establish these properties.
- FE-142 [P0] D · Simulate a three-second operation. Move the window and activate Cancel if available. Keep the event loop responsive. Close the window while waiting and discard results for views that no longer exist.
- FE-143 [P0] D · With unsaved changes, try closing the window and quitting the app. Test Save, Discard, Cancel or autosave recovery. Force a save failure and verify that both current content and the previous version remain safe.
- FE-144 [P1] D · Test minimum, normal and maximum window sizes, then restore. Move splitters to both limits. Keep the close button, primary action and panel content within reach.
- FE-145 [P1] D · Try 100%, 150% and 200% display scaling or supported OS equivalents. Move the window between monitors. Check text, icon sharpness, pointer coordinates and popup placement.
- FE-146 [P1] D · Reopen after disconnecting a monitor or reducing resolution. Constrain saved positions to the available work area. Keep the title bar and dialogs reachable.
- FE-147 [P1] D · Invoke the same command via menu, shortcut and context menu. Match its enabled state to the selection and follow OS conventions for Ctrl or Command. Test Undo and Redo with focus in a text editor.
- FE-148 [P1] D · Open two documents. Test a dialog owned by the second window, Escape and app switching. Return focus to the correct owner. A document-modal dialog should block other documents only when justified.
- FE-149 [P1] D · Test the native file picker with cancellation, non-ASCII names, read-only locations, missing files and overwrites. Remember the last selected path only when permitted.
- FE-150 [P1] D · Open files via the menu and drag and drop. Include invalid formats and multiple files. Report results per file. Never execute file contents as commands.
- FE-151 [P1] D · Test OS theme, text size and reduced motion changes at runtime or after restart, as supported. If the OS lacks a motion preference, offer an app setting or a static UI.
- FE-152 [P1] D · Test the release package from a different working directory and a fresh user profile. Verify that assets, fonts, translations and plugins load without the development directory.
- FE-153 [P0] H · Restrict host commands and permissions per window. Validate payloads on the host. In a local fixture, verify that the host rejects unauthorized commands even when invoked outside the UI.
- FE-154 [P1] H · Run the packaged WebView on the target OS. Test focus across the host boundary, duplicate shortcuts, external links and loss of the host connection. Each shortcut should execute once.
- FE-155 [P1] D · Test closing, hiding to the tray if supported, reopening and quitting completely. Verify that workers, timers, file locks and tray icons follow the expected cleanup rules.

### Additional checks for custom controls

- **FE-144 / title bar** · Drag empty space to move the window. Click minimize, maximize, close and menu buttons, then try dragging from a field. Controls should receive input without moving the window. Repeat after restoring the window and changing DPI. In Electron, restrict `app-region: drag` to handles and use `app-region: no-drag` for controls. In other toolkits, use native hit testing or drag region APIs. [Electron](https://www.electronjs.org/docs/latest/tutorial/custom-window-interactions)
- **FE-147 / selection** · Limit `user-select: none` or its equivalent to nontext chrome or handle labels. Select and copy addresses, IDs and nonsensitive error messages with the pointer and keyboard. Keep data text selectable.
- **FE-147 / dense toolbars** · Group Delete separately from Save. Follow OS guidance or start with an 8-logical-unit gap between the edges of click targets if guidance is unavailable. Click near boundaries at different scales and check for overlapping hitboxes. Move controls into a menu when space runs out. Verify safeguards for irreversible actions under FE-055.

## Desktop adapter

Look for evidence in the manifest **and** the code that creates windows. Use each example only if the toolkit is installed. For other toolkits, find equivalent APIs in the project’s version. Run the applicable checks from FE-141–155.

| Evidence | How to apply it |
|---|---|
| JavaFX · `pom.xml`, Gradle, FXML, `Application` | Follow JavaFX controls, layout panes and stylesheets. Run I/O in a `Task` or worker and apply results on the JavaFX Application Thread. Check labelFor, focus and accessible text. [Task](https://openjfx.io/javadoc/21/javafx.graphics/javafx/concurrent/Task.html) |
| Swing · `JFrame`, `JPanel` | Use layout managers, UI defaults and shared Action instances. Run heavy work in SwingWorker and update widgets on the Event Dispatch Thread. Test mnemonics and AccessibleContext. [EDT](https://docs.oracle.com/javase/tutorial/uiswing/concurrency/dispatch.html) |
| C++ Qt · CMake, `QApplication`, Widgets or QML | Follow the project’s layouts, palette and style. Use signals and slots with GUI receivers and queued delivery across threads. Check receiver lifetimes and accessible names for custom controls. [Qt](https://doc.qt.io/qt-6/threads-qobject.html) |
| Native Rust · `Cargo.toml`, Slint, egui/eframe or iced | Identify the event loop. In Slint, deliver results with `invoke_from_event_loop` and handle windows that have closed. In immediate-mode UIs, retain state across frames and avoid restarting I/O on every redraw. Test the actual accessibility integration. [Slint](https://docs.slint.dev/latest/docs/rust/slint/fn.invoke_from_event_loop) |
| Python · [PySide/PyQt](https://doc.qt.io/qtforpython-6/), Tkinter or GTK | Check toolkit bindings, the main loop and resource loaders. For Qt, follow the same GUI thread rules as C++ Qt. Test callbacks after window closure. |
| C#/.NET · [WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/overview/), [WinUI](https://learn.microsoft.com/en-us/windows/apps/winui/winui3/) or Avalonia | Check XAML or code-based views, bindings, commands and theme resources. Test value changes, validation, button states and focus navigation after replacing a view. |
| Swift · [SwiftUI](https://developer.apple.com/documentation/swiftui) or AppKit on macOS | Test Command menus, the active document, per-window actions and VoiceOver. Verify that shortcuts apply to the correct window. |
| Dart · [Flutter desktop](https://docs.flutter.dev/platform-integration/desktop) or Kotlin Compose Desktop | Test resizing without state loss, the mouse wheel, keyboard, OS accessibility semantics and text scaling. Use D for toolkit UIs even when they draw their own controls. |
| Tauri · `src-tauri`, `tauri.conf.*`, WebView | Check host and plugin version compatibility. On v2, inspect capabilities, per-window and per-WebView permissions, and host validation of Rust command payloads. Compare the browser DOM with packaged WebView behavior. [Processes](https://v2.tauri.app/concept/process-model/) · [Capabilities](https://v2.tauri.app/security/capabilities/) |
| Electron · main, preload, renderer | Check context isolation, preload API boundaries and IPC validation in the main process. Test menu and renderer shortcuts for duplicate execution. [Electron security](https://www.electronjs.org/docs/latest/tutorial/security) |
