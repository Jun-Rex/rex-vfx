# 手搓地球

![手搓地球](../../previews/hand-rolled-earth.webp)

两手搓出一颗地球，一路钻到一扇还亮着的窗，天上一只大手替加班的人拧亮月亮，再退回手心。33 秒半，带声音，想出镜的话，能换成你自己的手。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/hand-rolled-earth/SKILL.md，照着帮我做一条「手搓地球」的视频。
先问我窗里那个人穿什么颜色、结尾写不写字、要不要换成我自己的手，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
先出小样给我看，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：窗里的人穿什么颜色，结尾写不写字，要不要换成自己的手。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill hand-rolled-earth
```

装好后新开一个对话，说「用 hand-rolled-earth 帮我做一条手搓地球」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
