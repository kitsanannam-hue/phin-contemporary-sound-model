# data_collector_v2.py - Improved Data Collection and Transcription Script
import subprocess
import os
import json
from pathlib import Path
import shutil
import pretty_midi
import numpy as np
from tqdm.notebook import tqdm # ใช้ tqdm.notebook สำหรับ Colab

# ข้อมูลวิดีโอจาก youtube_sources.md
# **สำคัญ: ผู้ใช้ต้องแก้ไขรายการนี้ใน Colab Notebook**
YOUTUBE_SOURCES = [
    {
        "url": "https://www.youtube.com/watch?v=ksZ3DWA9mPE",
        "lai": "พื้นฐาน",
        "channel": "ดุลย์เพลงพิณ"
    },
    {
        "url": "https://www.youtube.com/watch?v=ZRK75tNHqKc",
        "lai": "เทคนิคไหลพิณ",
        "channel": "M MUSIC GROUP"
    },
    {
        "url": "https://www.youtube.com/watch?v=aQZEN3y8zWo",
        "lai": "มโหรีอีสาน",
        "channel": "สตีฟ ฐิติวัสส์"
    }
]

def download_audio(video_list, output_dir="raw_audio"):
    """ดาวน์โหลดเสียงจาก YouTube URLs เป็นไฟล์ WAV คุณภาพสูง"""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    print(f"\n--- Starting Audio Download to {output_dir} ---")
    downloaded_files = []
    
    for i, video in enumerate(video_list):
        lai_name = video.get('lai', 'unknown')
        channel_name = video.get('channel', 'unknown')
        print(f"\n[{i+1}/{len(video_list)}] Downloading: {lai_name} ({channel_name})...")
        
        # สร้างชื่อไฟล์เอาต์พุตที่ปลอดภัย
        safe_title = f"{channel_name}_{lai_name}".replace(" ", "_").replace("/", "_").replace(":", "_")
        output_template = os.path.join(output_dir, f"{safe_title}.%(ext)s")
        
        cmd = [
            "yt-dlp",
            "-f", "bestaudio[ext=m4a]", # ใช้ m4a เพื่อคุณภาพเสียงที่ดีที่สุดก่อนแปลง
            "--extract-audio",
            "--audio-format", "wav",
            "--audio-quality", "0", # คุณภาพสูงสุด
            "--output", output_template,
            video["url"]
        ]
        
        try:
            # รัน yt-dlp
            result = subprocess.run(cmd, check=True, capture_output=True, text=True)
            
            # หาชื่อไฟล์ที่ดาวน์โหลด
            file_path = None
            for line in result.stdout.split('\n'):
                if "Destination" in line and line.strip().endswith(".wav"):
                    file_path = line.split(':')[-1].strip()
                    break
            
            if file_path and os.path.exists(file_path):
                downloaded_files.append(file_path)
                print(f"✓ Done: {file_path}")
            else:
                print(f"❌ Download failed or WAV file not found for {lai_name}. Check yt-dlp output.")
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Error downloading {lai_name}: {e.stderr}")
        except FileNotFoundError:
            print("❌ Error: yt-dlp not found. Please ensure it is installed.")
            break
            
    return downloaded_files

def transcribe_with_basic_pitch(audio_files, output_dir="ground_truth/midi_basic_pitch"):
    """แปลงไฟล์เสียง WAV เป็น MIDI โดยใช้ Basic Pitch"""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    print(f"\n--- Starting Audio-to-MIDI Transcription with Basic Pitch ---")
    midi_files = []
    
    # ใช้ tqdm สำหรับแสดงความคืบหน้า
    for i, audio_path in enumerate(tqdm(audio_files, desc="Transcribing Audio")):
        audio_path = Path(audio_path)
        print(f"[{i+1}/{len(audio_files)}] Transcribing: {audio_path.name}...")
        
        try:
            # ใช้ basic-pitch CLI
            # basic-pitch <input_audio_path> <output_directory>
            cmd = ["basic-pitch", str(audio_path), output_dir]
            subprocess.run(cmd, check=True, capture_output=True, text=True)
            
            # Basic Pitch จะสร้างโฟลเดอร์ย่อยใน output_dir
            midi_name_stem = audio_path.stem
            
            # ค้นหาไฟล์ MIDI ที่สร้างโดย Basic Pitch
            midi_files_found = list(Path(output_dir).glob(f"*/{midi_name_stem}_basic_pitch.mid"))
            
            if midi_files_found:
                original_midi_path = midi_files_found[0]
                new_midi_path = Path(output_dir) / f"{midi_name_stem}.mid"
                
                # ย้ายไฟล์ MIDI ออกมาและลบโฟลเดอร์ย่อย
                shutil.move(original_midi_path, new_midi_path)
                shutil.rmtree(original_midi_path.parent)
                
                midi_files.append(str(new_midi_path))
                print(f"✓ MIDI created: {new_midi_path.name}")
            else:
                print(f"⚠️ Could not find MIDI file for {audio_path.name}. Transcription might have failed.")
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Error transcribing {audio_path.name}: {e.stderr}")
        except FileNotFoundError:
            print("❌ Error: basic-pitch not found. Please ensure it is installed.")
            break
            
    return midi_files

def midi_to_jsonl_format(midi_path, lai_name="Augmented_Data", source_url=""):
    """แปลงไฟล์ MIDI เป็นรูปแบบ JSONL ที่เข้ากันได้กับ Dataset เดิม"""
    try:
        midi_data = pretty_midi.PrettyMIDI(midi_path)
        notes = []
        
        # ดึงโน้ตจากเครื่องดนตรีทั้งหมด
        for instrument in midi_data.instruments:
            for note in instrument.notes:
                notes.append({
                    "pitch": note.pitch,
                    "start": note.start,
                    "end": note.end,
                    "duration": note.end - note.start,
                    "velocity": note.velocity
                })
        
        # เรียงตามเวลาเริ่มต้น
        notes.sort(key=lambda x: x['start'])
        
        # สร้าง JSONL object
        jsonl_entry = {
            "id": Path(midi_path).stem, 
            "lai_name": lai_name,
            "source": f"BasicPitch_Transcription_from_YouTube ({source_url})",
            "tempo": midi_data.estimate_tempo(),
            "total_notes": len(notes),
            "notes": notes
        }
        
        return jsonl_entry
        
    except Exception as e:
        print(f"❌ Error processing MIDI {Path(midi_path).name}: {e}")
        return None

def main_collector(video_list=YOUTUBE_SOURCES):
    """ฟังก์ชันหลักสำหรับการรวบรวมข้อมูล"""
    
    # 1. ดาวน์โหลดเสียง
    raw_audio_dir = "phin_ai_dataset/raw_audio"
    downloaded_files = download_audio(video_list, raw_audio_dir)
    
    if not downloaded_files:
        print("\n--- No audio files downloaded. Cannot proceed to transcription. ---")
        return []
        
    # 2. แปลงเป็น MIDI
    midi_output_dir = "phin_ai_dataset/ground_truth/midi_basic_pitch"
    midi_files = transcribe_with_basic_pitch(downloaded_files, midi_output_dir)
    
    # 3. แปลง MIDI เป็น JSONL
    new_jsonl_data = []
    
    # สร้าง mapping จากชื่อไฟล์ที่ดาวน์โหลดไปยังข้อมูลวิดีโอเดิม
    file_to_video_map = {}
    for video in video_list:
        lai_name = video.get('lai', 'unknown')
        channel_name = video.get('channel', 'unknown')
        safe_title = f"{channel_name}_{lai_name}".replace(" ", "_").replace("/", "_").replace(":", "_")
        file_to_video_map[safe_title] = video
        
    print("\n--- Converting MIDI to JSONL Format ---")
    for midi_file in tqdm(midi_files, desc="Converting to JSONL"):
        file_stem = Path(midi_file).stem
        
        # ค้นหาข้อมูลวิดีโอที่เกี่ยวข้อง
        video_info = file_to_video_map.get(file_stem, {})
        lai_name = video_info.get('lai', 'Augmented_Data')
        source_url = video_info.get('url', 'N/A')
        
        entry = midi_to_jsonl_format(midi_file, lai_name=lai_name, source_url=source_url)
        if entry:
            new_jsonl_data.append(entry)
            
    print(f"\n--- Successfully converted {len(new_jsonl_data)} new MIDI files to JSONL format. ---")
    return new_jsonl_data

if __name__ == "__main__":
    # This part is for local testing only. In Colab, we call main_collector() directly.\n
    # main_collector()
    pass
