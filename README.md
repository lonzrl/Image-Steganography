# ZRL高级图片隐写工具 V6.0.2 渐变彩虹灯版

> 作者：**ZRL**

一款基于 PyQt5 开发的桌面图片隐写工具，采用炫酷的渐变彩虹灯主题界面。它将一个或多个文件/文件夹打包成 ZIP，并附加到载体图片的末尾，生成一个**既是合法图片、又是合法 ZIP** 的双重格式文件。图片可正常查看，将后缀名改为 `.zip` 即可解压出隐藏内容。

- 单文件可执行程序（PyInstaller `--onefile` 打包）
- 图形化操作，无需命令行
- 支持同时隐藏多个文件和整个文件夹
- 生成的图片保持原始外观，不损坏图片和隐藏文件

---

## 目录

- [功能特点](#功能特点)
- [运行环境](#运行环境)
- [项目结构](#项目结构)
- [使用说明](#使用说明)
- [从源码运行](#从源码运行)
- [PyInstaller 打包完整教程](#pyinstaller-打包完整教程)
- [常见问题](#常见问题)
- [免责声明](#免责声明)

---

## 功能特点

- **双重文件格式**：生成的文件既是合法图片（JPG/PNG/BMP/GIF/TIFF），又是合法的 ZIP 压缩包。
- **多文件 / 文件夹支持**：可一次性添加多个文件或整个文件夹批量隐藏。
- **图片预览**：选择载体图片后实时预览。
- **渐变彩虹灯 UI**：窗口背景每秒切换渐变颜色，霓虹风格按钮与进度条。
- **进度反馈**：处理过程在独立线程中执行，UI 不卡顿，实时显示状态日志和进度条。
- **单文件分发**：通过 PyInstaller 打包为单个 `.exe`，无需安装 Python 环境即可运行。

---

## 运行环境

### 直接使用打包版（推荐普通用户）

- Windows 7 / 10 / 11（64 位）
- 无需安装 Python 或任何依赖

### 从源码运行（推荐开发者）

- Python 3.8 ~ 3.12
- PyQt5

---

## 项目结构

```
ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版/
├── 图片隐写工具.py                                  # 主程序源码
├── icon.ico                                         # 应用图标
├── ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.spec      # PyInstaller 打包配置（单文件模式）
├── README.md                                        # 本说明文档
├── build/                                           # PyInstaller 打包中间产物（自动生成）
└── dist/                                            # PyInstaller 打包输出目录（自动生成）
    └── ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.exe   # 最终单文件可执行程序
```

---

## 使用说明

### 1. 启动程序

双击运行 `dist/ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.exe`，或在源码目录执行：

```powershell
python 图片隐写工具.py
```

### 2. 隐写（隐藏文件到图片）

1. 点击 **「选择图片...」** 按钮，选择一张载体图片（支持 jpg / jpeg / png / bmp / gif / tiff）。
2. 在右侧「要隐藏的文件/文件夹」区域：
   - 点击 **「添加文件...」** 选择一个或多个文件；
   - 或点击 **「添加文件夹...」** 选择整个文件夹（会递归包含子目录）。
   - 如需移除，选中列表项后点击 **「移除选中项」**。
3. 点击底部 **「创建隐藏文件」** 按钮。
4. 在弹出的保存对话框中选择输出路径（默认保存到 `~/NeonStegOutput/` 目录，文件名形如 `原名_secret.原后缀`）。
5. 等待进度条走完，提示成功即完成。

### 3. 提取（从生成文件中取出隐藏内容）

生成的文件本身就是合法的 ZIP，提取方式任选其一：

- **方法 A（改后缀）**：将生成的图片文件后缀名改为 `.zip`，然后双击用解压软件打开。
- **方法 B（直接打开）**：用 7-Zip、WinRAR、Bandizip 等压缩软件直接打开该图片文件，即可看到内部隐藏的文件列表。
- **方法 C（命令行）**：
  ```powershell
  Copy-Item "载体图片.jpg" "隐藏内容.zip"
  Expand-Archive "隐藏内容.zip" -DestinationPath "解压目录"
  ```

> 提示：图片仍然可以正常用看图软件打开，外观与原图片一致。

---

## 从源码运行（最小依赖）

仅需安装运行时依赖即可直接运行源码：

```powershell
pip install PyQt5
```

```powershell
python 图片隐写工具.py
```

---

## PyInstaller 打包完整教程（从零开始到生成 exe）

本节面向希望**从安装 Python 库开始，一步步打包出单文件 exe** 的用户，覆盖完整流程：环境检查 → 安装库 → 准备资源 → 配置 spec → 执行打包 → 验证 → 清理分发。

### 第 1 步：检查 Python 环境

要求 Python 3.8 ~ 3.12（建议 3.10 或 3.11，兼容性最佳）。

```powershell
# 查看 Python 版本
python --version

# 查看 pip 版本并升级到最新（可选但推荐）
python -m pip install --upgrade pip
```

> 若 `python` 命令不存在，请先前往 https://www.python.org/downloads/ 下载安装，并在安装时勾选 **"Add Python to PATH"**。

### 第 2 步：安装运行时依赖（PyQt5）

本工具基于 PyQt5 开发，必须先安装：

```powershell
pip install PyQt5
```

验证安装成功：

```powershell
python -c "import PyQt5; from PyQt5.QtWidgets import QApplication; print('PyQt5 安装成功')"
```

### 第 3 步：安装打包工具 PyInstaller

```powershell
pip install pyinstaller
```

验证安装成功：

```powershell
pyinstaller --version
```

> 如需指定版本：`pip install pyinstaller==6.11.1`

### 第 4 步：（可选但推荐）安装 UPX 压缩工具

UPX 可以显著压缩 exe 体积（通常可压缩 30%~50%）：

1. 前往 https://github.com/upx/upx/releases 下载 Windows 版（如 `upx-4.x.x-win64.zip`）。
2. 解压后得到 `upx.exe`。
3. 将 `upx.exe` 放到以下任一位置：
   - Python 的 `Scripts/` 目录（如 `C:\Users\你的用户名\AppData\Local\Programs\Python\Python311\Scripts\`）
   - 或任何已加入系统 `PATH` 的目录
4. 验证：
   ```powershell
   upx --version
   ```
5. spec 文件中已设置 `upx=True`，安装后会自动生效。

### 第 5 步：准备项目资源文件

确保项目根目录下存在以下文件（缺一不可）：

| 文件 | 作用 |
| --- | --- |
| `图片隐写工具.py` | 主程序源码（打包入口） |
| `icon.ico` | 应用图标（会被打包进 exe） |
| `ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.spec` | PyInstaller 打包配置文件 |

进入项目目录：

```powershell
cd "e:\ZRL\项目\ZRL高级图片隐写工具\ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版"
```

### 第 6 步：（可选）先运行源码自测

打包前先确认源码能正常跑起来，避免把运行时错误打进 exe：

```powershell
python 图片隐写工具.py
```

看到主窗口正常显示、能选择图片和文件，即可关闭并继续下一步。

### 第 7 步：清理旧打包产物（如存在）

如果之前打过包，建议先清理 `build/` 和 `dist/`，避免缓存干扰：

```powershell
# PowerShell 命令
Remove-Item -Recurse -Force build -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force dist -ErrorAction SilentlyContinue
```

### 第 8 步：使用 spec 文件打包（推荐方式）

本项目已附带 `ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.spec`，**已配置为单文件模式**，关键配置说明：

```python
# spec 关键配置说明
a = Analysis(
    ['图片隐写工具.py'],          # 入口脚本
    datas=[('icon.ico', '.')],   # 把图标打包进 exe
    ...
)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,                  # 单文件模式：把二进制依赖合入 exe
    a.datas,                     # 单文件模式：把数据文件合入 exe
    exclude_binaries=False,      # 关键：False 表示单文件
    name='ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版',  # 输出 exe 名称
    upx=True,                    # 启用 UPX 压缩（需先安装 UPX）
    console=False,               # 无控制台黑框（GUI 程序必选）
    icon=['icon.ico'],           # exe 图标
)
# 注意：单文件模式下不需要 COLLECT 段
```

执行打包命令（在项目根目录下运行）：

```powershell
pyinstaller "ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.spec"
```

打包过程会输出大量日志，看到最后一行 `Building EXE from EXE-00.toc completed successfully.` 即代表成功。

### 第 9 步：验证打包结果

打包完成后：

- 单文件 exe 位于 `dist/ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.exe`
- 中间产物在 `build/` 目录（可安全删除）

测试运行：

```powershell
# 方式一：命令行启动
.\dist\ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.exe

# 方式二：直接在资源管理器中双击 dist 下的 exe
```

确认主窗口正常打开、渐变背景动效正常、能完整走通"选图 → 添加文件 → 生成 → 提取"流程即可。

### 第 10 步（可选）：使用命令行直接打包（无需 spec）

如果不想用 spec 文件，也可以用一条命令直接打包为单文件：

```powershell
pyinstaller --onefile --noconsole --name "ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版" --icon icon.ico --add-data "icon.ico;." 图片隐写工具.py
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `--onefile` | 打包为单文件 exe |
| `--noconsole` / `--windowed` | 不显示控制台黑窗（GUI 程序必选） |
| `--name` | 输出 exe 的名称 |
| `--icon` | exe 图标 |
| `--add-data "源;目标"` | 把额外资源打包进 exe（Windows 用分号 `;` 分隔，Linux/macOS 用冒号 `:`） |

> 注意：使用 `--add-data` 后，程序内访问 `icon.ico` 时需要使用 `sys._MEIPASS` 解析路径。本工具未在运行时引用 `icon.ico`，因此 spec 方式更稳妥。

### 第 11 步：清理与分发

打包成功后可以删除：

- `build/` 目录（中间缓存）
- `dist/` 下的临时文件（保留最终 exe 即可）

```powershell
Remove-Item -Recurse -Force build -ErrorAction SilentlyContinue
```

直接将 `dist/ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.exe` 分发给用户即可独立运行，**无需安装 Python 环境**。

### 打包流程一览（速查版）

完成上述步骤的完整命令链汇总（在项目根目录依次执行）：

```powershell
# 1. 升级 pip
python -m pip install --upgrade pip

# 2. 安装运行时依赖
pip install PyQt5

# 3. 安装打包工具
pip install pyinstaller

# 4. 自测源码（可选）
python 图片隐写工具.py

# 5. 清理旧产物（可选）
Remove-Item -Recurse -Force build -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force dist -ErrorAction SilentlyContinue

# 6. 使用 spec 打包为单文件 exe
pyinstaller "ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.spec"

# 7. 测试运行
.\dist\ZRL高级图片隐写工具_V6.0.2渐变彩虹灯版.exe

# 8. 清理中间产物（可选）
Remove-Item -Recurse -Force build -ErrorAction SilentlyContinue
```

### 打包常见问题

| 问题 | 解决方案 |
| --- | --- |
| `pip install` 下载慢 | 使用国内镜像：`pip install PyQt5 -i https://pypi.tuna.tsinghua.edu.cn/simple` |
| `pyinstaller` 命令未找到 | 用 `python -m PyInstaller ...` 代替，或确认 `Scripts/` 目录已加入 `PATH` |
| 杀毒软件误报 | 单文件打包易被误报，可将 exe 加入白名单，或改用目录模式打包（去掉 `--onefile`，spec 中保留 `COLLECT`） |
| 打包后 exe 体积过大 | 安装 UPX 并保持 `upx=True`；或在 spec 的 `excludes=[]` 中排除未使用的模块 |
| 启动 exe 闪退无报错 | 临时把 spec 中 `console=False` 改为 `console=True` 重新打包，双击运行查看控制台报错信息 |
| 中文路径乱码 | 确保打包时工作目录路径不含特殊字符；spec 文件以 UTF-8 编码保存 |
| 双击 exe 启动慢 | 单文件模式首次启动需将内容解压到临时目录，属正常现象；如需秒开请改用目录模式 |
| `ModuleNotFoundError: No module named 'PyQt5'` | 说明打包时用的 Python 环境与安装 PyQt5 的环境不一致，请确认 `pip` 和 `pyinstaller` 来自同一个 Python |

---

## 常见问题

**Q1：生成的图片为什么和原图大小不一样？**
A：因为附加了 ZIP 数据，文件会变大，增加的体积约等于隐藏内容压缩后的大小。

**Q2：所有图片格式都支持吗？**
A：推荐使用 JPG / PNG。部分格式（如某些 BMP）在严格校验下可能因附加数据被识别为损坏，但 ZIP 部分仍可正常解压。

**Q3：隐藏的内容会被图片查看器看到吗？**
A：不会。图片查看器只读取图片头部数据，附加在末尾的 ZIP 数据不会影响图片显示。

**Q4：可以隐藏多大的文件？**
A：理论上仅受磁盘空间限制。但建议隐藏内容不要过大，以免引起怀疑或影响传输。

---

## 免责声明

本工具仅供**合法的数据隐藏学习、CTF 竞赛、个人文件保护**等正当用途。请勿用于传播违法信息、规避审查或任何违法违规活动。使用者因不当使用本工具所产生的一切后果，由使用者本人承担，作者不承担任何责任。

---

© ZRL · 版本 V6.0.2 渐变彩虹灯版
