import os
import shutil
import subprocess
from pathlib import Path
from datetime import datetime
from moviepy import VideoFileClip
import traceback

# Paths
PROJECT_ROOT = Path(os.environ["LIGHTLAB_PROJECT_ROOT"]).expanduser()
DEST_ROOT = Path(os.environ["LIGHTLAB_DEST_ROOT"]).expanduser()
LOG_DIR = Path(os.environ.get("LIGHTLAB_LOG_DIR", Path.home() / ".local" / "state" / "lightlab-datapipeline"))
LOG_DIR.mkdir(parents=True, exist_ok=True)
LOG_PATH = LOG_DIR / f"copy_training_data_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

# Logging utility
log = open(LOG_PATH, 'w', encoding='utf-8')
def log_message(message):
    print(message)
    log.write(message + "\n")

# Stats
pair_count = 0
total_duration = 0.0  # seconds

def get_latest_version_path(base_path):
    if not base_path or not base_path.exists():
        log_message(f"Missing or invalid review path: {base_path}")
        return None
    versions = [d for d in base_path.iterdir() if d.is_dir() and d.name.startswith('v')]
    if not versions:
        log_message(f"No version directories in: {base_path}")
        return None
    return max(versions, key=lambda x: int(x.name[1:]))

def convert_to_mp4(source_file: Path, target_file: Path):
    try:
        subprocess.run([
            "ffmpeg", "-y", "-i", str(source_file),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an",  # remove audio
            str(target_file)
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        log_message(f"Converted to MP4: {target_file.name}")
        return True
    except Exception as e:
        log_message(f"FFmpeg conversion failed for {source_file}: {e}")
        return False

def get_video_duration(file_path: Path) -> float:
    try:
        with VideoFileClip(str(file_path)) as clip:
            return clip.duration
    except Exception as e:
        log_message(f"Error reading video duration for {file_path}: {e}")
        return 0.0

def process_and_convert(source_dir, dest_dir, tag) -> float:
    if not source_dir or not source_dir.exists():
        log_message(f"{tag} directory missing: {source_dir}")
        return 0.0

    dest_dir.mkdir(parents=True, exist_ok=True)

    for file in source_dir.iterdir():
        if file.suffix.lower() in ['.mov', '.mp4']:
            target_file = dest_dir / (file.stem + ".mp4")
            
            # Skip if already processed
            if target_file.exists():
                log_message(f"{tag} already processed, skipping: {target_file}")
                return get_video_duration(target_file)

            if convert_to_mp4(file, target_file):
                return get_video_duration(target_file)
            break

    log_message(f"No movie file found in {tag} directory: {source_dir}")
    return 0.0

def report_summary():
    minutes, seconds = divmod(total_duration, 60)
    log_message(f"\n--- Completed Processing ---")
    log_message(f"Total before/after pairs processed: {pair_count}")
    log_message(f"Total video duration: {int(minutes)} min {int(seconds)} sec")
    log.close()
    print(f"\nLog saved to: {LOG_PATH}")

def main():
    global pair_count, total_duration

    try:
        for episode in (PROJECT_ROOT / "episodes").iterdir():
            if not episode.is_dir():
                continue
            for sequence in (episode / "sequences").iterdir():
                if not sequence.is_dir():
                    continue
                for shot in (sequence / "shots").iterdir():
                    if not shot.is_dir():
                        continue
                    shot_id = shot.name
                    log_message(f"\nProcessing Shot: {episode.name}/{sequence.name}/{shot_id}")

                    # BEFORE
                    anim_review_path = shot / "anim" / "review" / "animation"
                    latest_anim_version = get_latest_version_path(anim_review_path)
                    before_dest = DEST_ROOT / "episodes" / episode.name / "sequences" / sequence.name / "shots" / shot_id / "before"
                    before_duration = process_and_convert(latest_anim_version, before_dest, "BEFORE")

                    # AFTER
                    comp_review_path = shot / "cmp" / "review" / "comp"
                    latest_comp_version = get_latest_version_path(comp_review_path)
                    after_dest = DEST_ROOT / "episodes" / episode.name / "sequences" / sequence.name / "shots" / shot_id / "after"
                    after_duration = process_and_convert(latest_comp_version, after_dest, "AFTER")

                    if before_duration > 0 and after_duration > 0:
                        pair_count += 1
                        total_duration += before_duration + after_duration

    except Exception as e:
        log_message("\n--- ERROR ENCOUNTERED ---")
        log_message(traceback.format_exc())
    finally:
        report_summary()

if __name__ == "__main__":
    main()