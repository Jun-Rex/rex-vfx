# 愿望灯

![愿望灯](../../previews/wish-lanterns.webp)

两段。12 秒点亮一盏灯，出一句话。33 秒满天的灯，一条愿望一盏，最后收成一条河。愿望用你自己收来的，AI 不许替你编。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/wish-lanterns/SKILL.md，照着帮我做「愿望灯」的视频。
先问我做哪一段、灯下面写哪句话、愿望收了没有，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
愿望只用我真收到的，没收齐就用测试文字先看效果，别替别人编。
先出小样给我看，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：做哪一段，灯下写哪句话，愿望收了没有，最后那盏灯写什么。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill wish-lanterns
```

装好后新开一个对话，说「用 wish-lanterns 帮我做一条愿望灯」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
