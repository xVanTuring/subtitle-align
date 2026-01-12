# 字幕对齐工具

一个简单的 Python 工具，用于调整字幕文件的时间轴。

## 支持格式

- SRT (.srt)
- ASS (.ass)

## 使用方法

```bash
python subtitle_align.py <offset_ms> <subtitle_file>
```

### 参数说明

- `offset_ms`: 时间偏移量（毫秒）
  - 正数：字幕延后
  - 负数：字幕提前
- `subtitle_file`: 字幕文件路径

### 示例

```bash
# 字幕延后 1 秒
python subtitle_align.py 1000 movie.srt

# 字幕提前 500 毫秒
python subtitle_align.py -500 movie.ass

# 字幕延后 2.5 秒
python subtitle_align.py 2500 subtitle.srt
```

## 输出

程序会生成一个新文件，命名格式为 `原文件名_adjusted.扩展名`，不会覆盖原文件。

例如：
- `movie.srt` → `movie_adjusted.srt`
- `subtitle.ass` → `subtitle_adjusted.ass`
