# 倒着走的钟

![倒着走的钟](../../previews/reverse-clock.webp)

黑白画面只留一种颜色，全世界倒着走，只有一个人往前走，卡着拍子。将近一分钟，歌用你自己有权用的，那一种颜色和歌词字幕能换。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/reverse-clock/SKILL.md，照着帮我做一条「倒着走的钟」的视频。
先问我有没有自己有权用的歌、画面里那一种颜色用什么，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
先出小样给我看，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：有没有自己有权用的歌，副歌从第几秒开始，要不要歌词字幕，那一种颜色用什么。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill reverse-clock
```

装好后新开一个对话，说「用 reverse-clock 帮我做一条倒着走的钟」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
