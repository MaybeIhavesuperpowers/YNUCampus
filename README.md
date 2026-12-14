# 云南大学呈贡校区

从北门沿主轴上行到明远楼，或从图书馆前的水池看百年校庆夜景。这里提供同一座校园的两份可编辑工程。两者可以分别下载，也可以直接克隆仓库。

| 工程 | 下载 | 打开方式 |
| --- | --- | --- |
| Blender 5.2.5 LTS | [ynu_chenggong.blend](https://github.com/MaybeIhavesuperpowers/YNUCampus/releases/download/v1.0.0/ynu_chenggong.blend) | 在 Blender 中直接打开，材质与场景已内置 |
| Unreal Engine 5.9.0 | [YNUCampus-UE5.9.zip](https://github.com/MaybeIhavesuperpowers/YNUCampus/releases/download/v1.0.0/YNUCampus-UE5.9.zip) | 完整解压到较短的路径，用 UE 5.9 打开 `YNUCampus/YNUCampus.uproject` |

## Blender

时间轴第 1 帧为黄金时刻，第 2 帧为百年校庆夜景，第 3 帧为普通日景。在大纲视图中搜索 `Cam_S4_` 可找到 14 台观景相机。选中相机后按 `Ctrl + 小键盘 0` 设为活动相机，按 `F12` 渲染当前帧。

场景以米为单位，文典广场为坐标原点。植被和街景采用实例化布置。修改共享网格会同时影响引用该网格的实例。

## Unreal Engine

默认关卡为 `/Game/Maps/YNUCampus`，使用 Nanite 静态地形和 Lumen 光照。首次打开需要等待着色器编译和网格细节加载。

- 在编辑器顶部的「云大校园」菜单选择黄金时刻或百年校庆夜景。切换时可保留当前视角，等待几秒让曝光稳定。
- 菜单提供 14 个机位。建议先看「02 北门中轴」「05 图书馆水景」和「14 图书馆全景」。
- 点击播放，从文典广场出发。单击视口后用鼠标转向，WASD 移动，E 上升，Q 下降，Esc 停止。切换机位和光照前请先停止播放。
- 菜单使用工程自带的两个编辑器 Python 文件。无需安装系统 Python。光照切换会产生可撤销的关卡修改，想保留原始日景时请勿覆盖保存。

## 场景与数据

本项目为非官方校园可视化作品。建筑细部、高程和校外配景有简化，适合场景编辑和浏览。

地图与建筑轮廓 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，原始地图数据采用 ODbL 1.0。地形基于 [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) 的 Terrarium 高程瓦片重采样，访问日期为 2026 年 12 月 14 日。全球高程来源包括 USGS 的 SRTM、GMTED2010 及 NOAA 的 ETOPO1，详见 [Terrain Tiles 数据署名](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。
