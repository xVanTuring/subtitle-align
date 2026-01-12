#!/usr/bin/env python3
import re
import sys
from datetime import timedelta

def parse_time_srt(time_str):
    """Parse SRT time format: 00:00:20,000"""
    h, m, s = time_str.replace(',', '.').split(':')
    return timedelta(hours=int(h), minutes=int(m), seconds=float(s))

def parse_time_ass(time_str):
    """Parse ASS time format: 0:00:20.00"""
    parts = time_str.split(':')
    h = int(parts[0])
    m = int(parts[1])
    s = float(parts[2])
    return timedelta(hours=h, minutes=m, seconds=s)

def format_time_srt(td):
    """Format to SRT time: 00:00:20,000"""
    total_seconds = td.total_seconds()
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:06.3f}".replace('.', ',')

def format_time_ass(td):
    """Format to ASS time: 0:00:20.00"""
    total_seconds = td.total_seconds()
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = total_seconds % 60
    return f"{hours}:{minutes:02d}:{seconds:05.2f}"

def adjust_srt(content, offset_ms, zero_negative=True):
    """Adjust SRT subtitle timing"""
    offset = timedelta(milliseconds=offset_ms)
    lines = content.split('\n')
    result = []
    zero_time = timedelta(0)

    for line in lines:
        if '-->' in line:
            match = re.match(r'(\S+)\s+-->\s+(\S+)', line)
            if match:
                start = parse_time_srt(match.group(1)) + offset
                end = parse_time_srt(match.group(2)) + offset

                if offset_ms < 0 and zero_negative:
                    start = max(start, zero_time)
                    end = max(end, zero_time)

                result.append(f"{format_time_srt(start)} --> {format_time_srt(end)}")
            else:
                result.append(line)
        else:
            result.append(line)

    return '\n'.join(result)

def adjust_ass(content, offset_ms, zero_negative=True):
    """Adjust ASS subtitle timing"""
    offset = timedelta(milliseconds=offset_ms)
    lines = content.split('\n')
    result = []
    zero_time = timedelta(0)

    for line in lines:
        if line.startswith('Dialogue:'):
            parts = line.split(',', 9)
            if len(parts) >= 10:
                start = parse_time_ass(parts[1]) + offset
                end = parse_time_ass(parts[2]) + offset

                if offset_ms < 0 and zero_negative:
                    start = max(start, zero_time)
                    end = max(end, zero_time)

                parts[1] = format_time_ass(start)
                parts[2] = format_time_ass(end)
                result.append(','.join(parts))
            else:
                result.append(line)
        else:
            result.append(line)

    return '\n'.join(result)

def main():
    if len(sys.argv) < 3 or len(sys.argv) > 4:
        print("Usage: python subtitle_align.py <offset_ms> <subtitle_file> [--keep-negative]")
        print("Example: python subtitle_align.py -1000 subtitle.srt")
        print("         python subtitle_align.py -1000 subtitle.srt --keep-negative")
        sys.exit(1)

    offset_ms = int(sys.argv[1])
    subtitle_file = sys.argv[2]
    zero_negative = '--keep-negative' not in sys.argv

    with open(subtitle_file, 'r', encoding='utf-8') as f:
        content = f.read()

    if subtitle_file.endswith('.srt'):
        adjusted = adjust_srt(content, offset_ms, zero_negative)
    elif subtitle_file.endswith('.ass'):
        adjusted = adjust_ass(content, offset_ms, zero_negative)
    else:
        print("Error: Only .srt and .ass formats are supported")
        sys.exit(1)

    output_file = subtitle_file.rsplit('.', 1)[0] + '_adjusted.' + subtitle_file.rsplit('.', 1)[1]
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(adjusted)

    print(f"Adjusted subtitle saved to: {output_file}")

if __name__ == '__main__':
    main()
