<h1 align="center">ComfyUI_MediaAB</h1>

<p align="center">
  轻量、干净的 ComfyUI <b>图片 &amp; 视频</b> A/B 对比插件。<br>
  只有 <b>2 个节点</b>——不留临时图、不污染资产面板，画布放大分割线始终 <b>1px</b>，大视频同步逐帧跟手拖动。
</p>

<p align="center">
  <a href="README.md">English</a> &nbsp;|&nbsp; 简体中文
</p>

![图片 A/B 对比](docs/images/image-ab-compare.png)

## 为什么选 MediaAB？

ComfyUI 里常见的对比节点大多只支持图片、绑在几十个节点的“全家桶”扩展里，或者每次运行都往 `temp/`、`input/` 写文件，把右侧「资产」面板塞满重复的临时图。MediaAB 保持极简、轻快、干净：

| 核心体验 | 常见 A/B 节点 | ComfyUI_MediaAB |
| --- | --- | --- |
| **极简轻便** | 捆绑在庞大节点包中 | **仅 2 个节点**，纯原生 JS，轻量依赖，菜单干净 |
| **图片 + 视频双支持** | 多为仅支持图片 | **图片 A/B** 与 **视频 A/B** 统一交互体验 |
| **不留垃圾、不脏资产** | 拖入文件复制到 `input/`，临时图混入资产面板 | 本地拖入浏览器直读，连线图片纯内存预览——**零临时图、零资产污染** |
| **不跑工作流即拖即看** | 必须连线并运行队列才能看 | 直接从电脑或 ComfyUI「资产」面板拖入即可对比 |
| **像素级细节检视** | 画布放大时分割线变粗挡细节，抢滚轮缩放 | 画布任意放大分割线恒定 **1px**，同屏显示双侧分辨率，支持全屏，不抢画布滚轮/中键 |
| **视频同步 & 顺滑拖动** | 拖动卡顿、两路越播越偏 | 自动时钟同步、独立切换 A/B 音轨、`←`/`→` 逐帧步进、全关键帧跟手拖动 |

![视频 A/B 对比](docs/images/video-ab-compare.png)

## 快速上手

在 **添加节点 → MediaAB** 下即可找到两个节点（附带示例工作流：`workflows/MediaAB_Example.json`）。

### 1. 图片 A/B 对比（`Image A/B Compare`）
- **免运行直看**：点击 **选择 A / B**，或直接从电脑、ComfyUI「资产」面板把图片拖到节点上。
- **连线对比**：把两路 `IMAGE` 接到 `image_a` 和 `image_b`（接 `加载图像` 立即显示，接生成节点运行后更新）。
- **查看方式**：移动鼠标即可滑动分界线（无需按住拖动），支持切换 **滑动对比 / 并排显示 / A/B 切换** 及 **全屏查看**。

### 2. 视频 A/B 对比（`Video A/B Compare`）
- **支持输入**：直接拖入本地/资产视频，或连接原生 `VIDEO`、VideoHelperSuite 的 `Filenames`、视频路径字符串（支持 `input/`、`output/`、`temp/` 或绝对路径）。
- **播放控制**：点击画面或按 `空格` 播放/暂停，按 `←` / `→` 逐帧对比，可开关循环，并支持静音或单独监听 **A / B** 音轨。

## 安装

需要支持原生 `VIDEO` 类型的新版 ComfyUI 与新版前端。

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/xiaoshi-1990/ComfyUI_MediaAB.git
python -m pip install -r ComfyUI_MediaAB/requirements.txt
```

**Windows 便携版**请在包含 `python_embeded` 的根目录执行：

```bat
python_embeded\python.exe -m pip install -r ComfyUI\custom_nodes\ComfyUI_MediaAB\requirements.txt
```

重启 ComfyUI 并刷新页面（若未立即看到新节点，按 `Ctrl + F5` 强制刷新）。

## 贴心细节

- **智能分区拖放**：第一次拖入填 A，第二次填 B；两侧都有素材后，拖左半边换 A，拖右半边换 B，也可直接拖到对应按钮上。
- **真正零多余副本**：电脑拖入的本地文件仅在当前页面读取（刷新后重选，不上传）；资产面板拖入按原路径引用保存；连线 `IMAGE` 预览保存在带上限的内存缓存（最多 32 张 / 256 MB）。
- **大视频跟手拖动**：对位于 ComfyUI 目录内的视频，拖动时间轴时会在 `temp/media_ab_hd` 自动生成全关键帧代理（单文件上限 1 GB，总目录约 2 GB 自动 LRU 清理），松手立刻切回原始文件显示精确帧。
- **中英双语**：自动跟随 ComfyUI 语言设置，每个节点右上角均可单独点击 **EN / 中** 切换并随工作流保存。

## 开发与测试

```bash
python tests/test_video_ab.py
node --experimental-vm-modules --test tests/test_canvas_interactions.mjs tests/test_local_video_timing.mjs
node tests/test_image_ab.cjs
node tests/test_video_import.cjs
```

两个 `.cjs` 浏览器测试基于 [Playwright](https://playwright.dev/) 运行。

## 许可证

[MIT](LICENSE)
