# Color Picker Extension (取色器扩展)

基于 Python 开发的 Windows 简易取色工具。

## 功能特性 (Features)
- **全局快捷键**: 在任何地方按下 `F3` 即可激活。
- **屏幕取色**: 冻结屏幕画面，让您可以选取任意像素的颜色。
- **颜色信息**: 在光标附近显示 RGB、HEX 值以及最接近的颜色名称。
- **剪贴板**: 点击鼠标左键时，自动将 HEX 颜色值复制到剪贴板。

## 安装与运行 (Installation & Usage)

### 方式一：直接运行可执行文件 (推荐)
1.  进入 `dist` 文件夹。
2.  双击 `ColorPicker.exe`。
3.  程序将在后台静默运行（无窗口）。
4.  按下 `F3` 激活取色器。
5.  点击鼠标左键选取颜色，或按 `Esc` 退出。
6.  如需退出程序，请在任务管理器中结束 `ColorPicker.exe` 进程。

### 方式二：通过源码运行
1.  **前提条件**: 已安装 Python 3.x。
2.  **设置**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    pip install -r requirements.txt
    ```
3.  **运行**:
    ```bash
    .\venv\Scripts\python main.py
    ```

## 故障排除 (Troubleshooting)
- 如果覆盖层没有出现，请确保没有其他应用程序占用了该快捷键。
- 在多显示器设置中，覆盖层目前仅支持主显示器。如果您需要从辅助显示器取色，请先将目标窗口移至主屏幕。

