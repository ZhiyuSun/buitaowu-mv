# 素材放这里

仓库不包含歌曲和歌词，需要自己准备：

- `song.mp3`：歌曲音频
- `lyrics.lrc`：带时间码的歌词，UTF-8 编码

`lyrics.lrc` 的格式要求：

- 前三行依次是歌名（`歌名 - 歌手`）、`词：…`、`曲：…`，片头字幕会用到
- 之后每行一句 `[mm:ss.xx]歌词`，句中用空格断开
- 代码按行号引用歌词，所以总行数和顺序要与制作时一致：共 47 行，含前三行

也可以把文件放在别处，用环境变量指定：

```bash
export MV_SONG=/path/to/song.mp3
export MV_LRC=/path/to/lyrics.lrc
```
