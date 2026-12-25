# Rex VFX

照着我视频里的特效镜头，做一条你自己的。每条都有源码和做法，你说想换成什么，你的 AI 带着你做。

现在有 14 条，点进去就是。也可以在[我的主页](https://rex.openduckframe.cn/#work/vfx)上看片子、直接复制。

<table>
<tr><td width="50%" valign="top"><a href="skills/dive-into-a-word"><img src="previews/dive-into-a-word.webp" width="420" alt="钻进一个字"></a><br><b><a href="skills/dive-into-a-word">钻进一个字</a></b><br>镜头冲进屏幕上的一个字，穿过小灯、线路和芯片，再退出来</td><td width="50%" valign="top"><a href="skills/thank-you-me"><img src="previews/thank-you-me.webp" width="420" alt="老己，辛苦了"></a><br><b><a href="skills/thank-you-me">老己，辛苦了</a></b><br>除夕夜一回头，这一年的 365 个自己都站在身后</td></tr>
<tr><td width="50%" valign="top"><a href="skills/window-to-city"><img src="previews/window-to-city.webp" width="420" alt="一扇窗到一座城"></a><br><b><a href="skills/window-to-city">一扇窗到一座城</a></b><br>你的每一次记录亮一扇窗，退远了是一座城</td><td width="50%" valign="top"><a href="skills/wish-lanterns"><img src="previews/wish-lanterns.webp" width="420" alt="愿望灯"></a><br><b><a href="skills/wish-lanterns">愿望灯</a></b><br>大家的愿望，一条点一盏灯</td></tr>
<tr><td width="50%" valign="top"><a href="skills/pony-and-lamb"><img src="previews/pony-and-lamb.webp" width="420" alt="小马和小羊"></a><br><b><a href="skills/pony-and-lamb">小马和小羊</a></b><br>新年动画，最后天上显出你的祝福</td><td width="50%" valign="top"><a href="skills/birth-of-a-word"><img src="previews/birth-of-a-word.webp" width="420" alt="一个字的诞生"></a><br><b><a href="skills/birth-of-a-word">一个字的诞生</a></b><br>一句问话冲进屏幕，十五万个小家伙拼出一句回答</td></tr>
<tr><td width="50%" valign="top"><a href="skills/hand-rolled-earth"><img src="previews/hand-rolled-earth.webp" width="420" alt="手搓地球"></a><br><b><a href="skills/hand-rolled-earth">手搓地球</a></b><br>两手搓出一颗地球，能换成你自己的手</td><td width="50%" valign="top"><a href="skills/pc-to-rocket"><img src="previews/pc-to-rocket.webp" width="420" alt="电脑拼成火箭"></a><br><b><a href="skills/pc-to-rocket">电脑拼成火箭</a></b><br>一台电脑炸成 2082 个零件，拼成火箭飞走</td></tr>
<tr><td width="50%" valign="top"><a href="skills/before-coffee-lands"><img src="previews/before-coffee-lands.webp" width="420" alt="咖啡落地之前"></a><br><b><a href="skills/before-coffee-lands">咖啡落地之前</a></b><br>咖啡停在半空，屋里涌满数字</td><td width="50%" valign="top"><a href="skills/plastic-stool-migration"><img src="previews/plastic-stool-migration.webp" width="420" alt="塑料凳大迁徙"></a><br><b><a href="skills/plastic-stool-migration">塑料凳大迁徙</a></b><br>动物纪录片，主角是一大群塑料凳</td></tr>
<tr><td width="50%" valign="top"><a href="skills/i-get-you"><img src="previews/i-get-you.webp" width="420" alt="懂你意思"></a><br><b><a href="skills/i-get-you">懂你意思</a></b><br>两个大爷点了点头，全宇宙都跟着点头</td><td width="50%" valign="top"><a href="skills/crowd-mv"><img src="previews/crowd-mv.webp" width="420" alt="一群人一起往上走"></a><br><b><a href="skills/crowd-mv">一群人一起往上走</a></b><br>五个快撑不住的人互相扶一把，配你的歌</td></tr>
<tr><td width="50%" valign="top"><a href="skills/beat-synced-mv"><img src="previews/beat-synced-mv.webp" width="420" alt="卡着鼓点的 MV"></a><br><b><a href="skills/beat-synced-mv">卡着鼓点的 MV</a></b><br>一扇窗口跳几年，全踩在你那首歌的拍子上</td><td width="50%" valign="top"><a href="skills/reverse-clock"><img src="previews/reverse-clock.webp" width="420" alt="倒着走的钟"></a><br><b><a href="skills/reverse-clock">倒着走的钟</a></b><br>全世界倒着走，只有一个人往前走</td></tr>
</table>

三条配歌的，歌要你自己准备，用你有权用的。

## 最省事的用法，不用装

点开你想做的那条，把里面那段话复制给你的 AI。

要用能在你电脑上跑命令的 AI，比如 Claude Code、Codex。它会先问你换成什么，再看你的电脑行不行，先做一小条糊的给你看。你点头了，它才做正式的。

## 想装上，以后常用

一条片子就是一个 Skill，想做哪条装哪条：

```bash
npx skills add Jun-Rex/rex-vfx -g
```

用方向键和空格挑。电脑上要有 [Node.js](https://nodejs.org/) 22.20 以上。最后问要不要再装 `find-skills`，那是安装工具自己的，不想要就选 No。

装好后新开一个对话，说「帮我做一条钻进一个字，换成我的字」。

## 什么电脑能做

每条要求不一样，写在它自己的做法里，AI 会先替你查。大体是这样：

- **Linux**：我就是在 Linux 上做的，要英特尔或 AMD 的处理器，不用显卡。「咖啡落地之前」更挑，很多家用电脑的处理器跑不了。
- **Windows 10、11**：要先装一个微软自带的功能，AI 会带你装，中间可能要重启一次。我自己没在 Windows 上试过，所以先看小样。
- **Mac、很旧的电脑**：苹果芯片的 Mac 有几条能装上，但整条没渲过，先看小样。跑不了的，AI 会带你去网上借一台，比如 GitHub 的 Codespaces。个人账号每月有免费额度，多少以[它官网](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)写的为准。这条路我也没试过，先看小样。

做一条要花不少时间。我那台四核的机器一条大约一到四个小时，你的可能更久，开始前 AI 会按你的电脑算一遍。中间电脑别关、别睡眠。硬盘留 15G，「手搓地球」要 50G。

## 只有豆包、Kimi、ChatGPT 这类聊天 AI

它碰不到你的电脑，得你自己动手贴命令。两个办法：

- 装一个能跑命令的，比如 Claude Code、Codex，再把那段话粘给它。推荐这个。
- 打开 [Codespaces](https://codespaces.new/Jun-Rex/rex-vfx)，用 GitHub 账号登录，借一台电脑。再把 [GUIDE.md](GUIDE.md) 和那条的 `SKILL.md` 全文贴给聊天 AI，说「一步一步带我做，每次只给我一段命令」。它给一段，你贴进网页下面的黑框里，再把冒出来的字贴回给它。

## 注意

- 做出来的片子归你，随便发。工具和字体都能免费商用，「手搓地球」的地形数据要写一句来源，做法里有。
- 要花钱、要登录、要重启，AI 会先问你。没问就动手的，叫它停下。
- 密码自己输，别发给 AI。

## 我的其他 Skill

日常用好 AI、做视频、找工作、管好 AI 帮手，在 [rex-skills](https://github.com/Jun-Rex/rex-skills)。
