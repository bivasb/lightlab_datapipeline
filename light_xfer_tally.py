import os
from pathlib import Path
from moviepy import VideoFileClip
import traceback

# Base directory
DATASET_ROOT = Path(os.environ["LIGHTLAB_DATASET_ROOT"]).expanduser()

def get_video_duration(file_path: Path) -> float:
    """Get the duration of a video file in seconds."""
    try:
        with VideoFileClip(str(file_path)) as clip:
            return clip.duration
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return 0.0

def report_summary(shot_count, total_duration):
    minutes, seconds = divmod(total_duration, 60)
    print("\n--- Summary ---")
    print(f"Total shots processed: {shot_count}")
    print(f"Total video duration: {int(minutes)} minutes {int(seconds)} seconds")

def main():
    total_duration = 0.0
    shot_count = 0

    try:
        for episode in DATASET_ROOT.iterdir():
            if not episode.is_dir():
                continue
            for sequence in (episode / "sequences").iterdir():
                if not sequence.is_dir():
                    continue
                for shot in (sequence / "shots").iterdir():
                    if not shot.is_dir():
                        continue
                    before_dir = shot / "before"
                    if not before_dir.exists():
                        continue

                    # Find the first movie file in the 'before' folder
                    movie_files = list(before_dir.glob("*.mp4")) + list(before_dir.glob("*.mov"))
                    if movie_files:
                        file = movie_files[0]
                        duration = get_video_duration(file)
                        total_duration += duration
                        shot_count += 1
                        print(f"Processed {file} ({duration:.2f} seconds)")

    except Exception as e:
        print("\n--- ERROR ENCOUNTERED ---")
        print(traceback.format_exc())
    finally:
        # Whether error or successful finish, report tally
        report_summary(shot_count, total_duration)

if __name__ == "__main__":
    main()