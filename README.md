# 库洛挂机地牢 · 简体中文汉化版

> Kuro Idle Dungeon（v0.9.6h-beta）的简体中文汉化版本，基于原作者 Kuropone 的网页版制作。
>
> 在线试玩：**https://linlei0102.github.io/EndlessDungeon/**

---

## 这是什么

这是把 [Kuro Idle Dungeon](https://github.com/LinLei0102/EndlessDungeon) 全量汉化后的构建产物。原版是纯静态网页游戏（单页 + 压缩 JS），没有内建 i18n，因此汉化采用**构建期源码补丁**：解析 JS 字符串字面量，按「展示 / 逻辑」两种角色分别处理，再生成中文版与英文参照版。

## 功能

- 界面、数据表（物品 / 精英 / 神器 / 宠物 / 众神 / 技能 / 商店…）、战斗日志、教程气泡、帮助弹窗全部中文
- 设置 → 全局设置顶部可切换 **中文 / English**
- 存档管理增强：导出文本、下载 `.txt`、复制到剪贴板、从剪贴板粘贴、选择文件导入
- 修复了原版导入存档「先删档后校验」导致丢档的问题（现在校验失败会保留原存档）

## 本地运行

纯静态，但建议用 HTTP 打开（剪贴板读写、部分资源在 `file://` 下受限）：

```bash
# 方式一：任意静态服务器
python -m http.server 8898

# 方式二：Node
npx serve .
```

然后访问 `http://127.0.0.1:8898/index.html`。

> 页脚显示 `v0.9.6h-beta 汉化版` 即为汉化构建；没有「汉化版」三个字说明打开的是别的副本。

## 目录结构

```
index.html            中文主页面
index.en.html         英文对照页（语言切换用）
assets/               游戏资源（JS / CSS / 图片 / 字体）
  js/game.min.js        中文逻辑
  js/constant.min.js    中文数据表
  js/game.en.min.js     英文逻辑（参照）
  js/lang-switch.js     语言切换
build/                汉化构建脚本与词表（复现用，非运行必需）
  orig/                 原版三件套（补丁输入）
screenshots/          验收截图
汉化说明.md            部署与复现说明
汉化验收报告.md        逐轮验收记录（含问题与修复）
```

## 复现构建

`build/` 里的脚本假设工作副本位于同级 `repo/` 目录（即本站点根）。做法：

```bash
mkdir -p repo && cp -r index.html index.en.html assets orig repo/   # 准备副本
python build/build.py                                              # 重新生成
```

脚本会从 `build/orig/` 读取原版，按 `build/zh/` 与 `build/*.json` 词表重新打补丁，再注入语言切换并生成英文对照版。

## 已知限制

- **教程位图**（`assets/images/tutor-*.webp`）里的英文是图片内容，本仓库未重绘，共 17 张
- 部分**素材图标**原版缺失（40 余种药剂素材），统一使用占位图 `material-placeholder.svg`
- 随机人名为**规则音译**，长名/罕见名可能生硬；可改 `build/name_zh.json` 后重建

## 许可与致谢

- 游戏原作与素材版权归 **Kuropone** 所有，本仓库仅提供汉化文本与补丁层
- 汉化过程中未改动任何美术资源，仅新增一枚占位图标
- 若原作者有异议，请提 issue，会立即处理
