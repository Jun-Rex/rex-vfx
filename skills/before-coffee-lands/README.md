# 咖啡落地之前

![咖啡落地之前](../../previews/before-coffee-lands.webp)

咖啡甩出桌边那一刻停住，屏幕上每蹦一块字，满屋子涌出一片数字，咖啡砸地后落两行字。16 秒，带声音，两行字和屏幕上蹦的字都能换。这条挑处理器，AI 会先替你查。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/before-coffee-lands/SKILL.md，照着帮我做一条「咖啡落地之前」的视频。
先问我最后两行字想写什么、屏幕上想蹦什么字，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
先出小样给我看，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：最后两行字写什么，屏幕上蹦什么字。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill before-coffee-lands
```

装好后新开一个对话，说「用 before-coffee-lands 帮我做一条咖啡落地之前」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
