# 卡着鼓点的 MV

![卡着鼓点的 MV](../../previews/beat-synced-mv.webp)

镜头钻进老电脑，一扇窗口跳几年，一路冲到今天，动作全踩在你那首歌的拍子上。一分钟左右，歌用你自己有权用的，年份和屏幕里的字能换。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/beat-synced-mv/SKILL.md，照着帮我做一条「卡着鼓点的 MV」。
先问我用哪首歌、年份和屏幕里的字要不要换，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
歌我自己给，要有权用的。先告诉我你打算从歌的第几秒放起，再出小样给我听，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：用哪首歌（要有权用），年份和屏幕里的字换不换，要不要字幕。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill beat-synced-mv
```

装好后新开一个对话，说「用 beat-synced-mv 帮我做一条卡着鼓点的 MV」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
