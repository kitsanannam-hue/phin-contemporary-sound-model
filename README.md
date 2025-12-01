# 🎵 โปรเจกต์โมเดลสร้างเสียงพิณร่วมสมัย (Phin Contemporary Sound Model)

โปรเจกต์นี้เป็นการสร้างโมเดล Deep Learning เพื่อสร้างเสียงพิณอีสานร่วมสมัยที่ผสมผสานกับแนวคิด Jazz โดยใช้ข้อมูลจากการวิเคราะห์วิทยานิพนธ์ "Exploring Hybridizations of Thai Music Traditions with Jazz" โดย Tanarat Chaichana

## 📁 โครงสร้างไฟล์

```
phin_model/
├── README.md                                    # ไฟล์นี้
├── COLAB_USAGE_GUIDE.md                        # คู่มือการใช้งาน Colab Notebook
├── analysis_summary.md                          # สรุปการวิเคราะห์ข้อมูล
├── Phin_Contemporary_Sound_Model_Training.ipynb # Colab Notebook หลัก
│
├── Dataset และเอกสารประกอบ:
│   ├── phin_dataset.jsonl                      # Dataset หลัก (85 ตัวอย่าง)
│   ├── phin_dataset_info.md                    # ข้อมูลพื้นฐาน Dataset
│   ├── dataset_structure.md                    # โครงสร้าง Dataset
│   └── เอกสารอธิบาย Dataset เสียงพิณร่วมสมัย.md
│
├── ไฟล์ตัวอย่างเสียง:
│   ├── phin_wav_samples.zip                    # ไฟล์เสียง WAV ตัวอย่าง
│   └── phin_midi_dataset.zip                   # ไฟล์ MIDI ตัวอย่าง
│
├── สคริปต์ Python:
│   ├── generate_phin_dataset.py                # สร้าง Dataset
│   ├── jsonl_to_midi.py                        # แปลง JSONL เป็น MIDI
│   ├── midi_to_wav.py                          # แปลง MIDI เป็น WAV
│   └── train_model_boilerplate.py              # โค้ดเริ่มต้นสำหรับเทรน
│
└── เอกสารอ้างอิง:
    └── TanaratChaichana-PhDDissertation[complete]14_04_2022.pdf
```

## 🚀 เริ่มต้นใช้งาน

### ขั้นตอนที่ 1: เตรียมไฟล์

1. ดาวน์โหลดไฟล์ทั้งหมดจาก Google Drive
2. อัพโหลดไฟล์ `phin_dataset.jsonl` ไปยัง Google Drive ของคุณ
3. อัพโหลดไฟล์ `Phin_Contemporary_Sound_Model_Training.ipynb` ไปยัง Google Drive

### ขั้นตอนที่ 2: เปิด Notebook ใน Colab

1. คลิกขวาที่ไฟล์ `.ipynb` และเลือก "Open with" → "Google Colaboratory"
2. เปิดใช้งาน GPU: `Runtime` → `Change runtime type` → เลือก `T4 GPU`

### ขั้นตอนที่ 3: รัน Notebook

1. รัน Cell ทีละอันตามลำดับ
2. ปรับแก้ Path ของ Dataset ให้ตรงกับโครงสร้างใน Google Drive ของคุณ
3. รอให้โมเดลเทรนเสร็จ (ประมาณ 30-60 นาที)

**อ่านคู่มือฉบับเต็มได้ที่:** `COLAB_USAGE_GUIDE.md`

## 📊 Dataset

Dataset ประกอบด้วย 85 ตัวอย่างดนตรีที่แบ่งเป็น 2 ส่วนหลัก:

### Traditional Core (50 ตัวอย่าง)
- **Lai Yai** (A minor pentatonic): 20 ตัวอย่าง
- **Lai Noi** (A major pentatonic): 15 ตัวอย่าง
- **Lai Sutsanaen** (A Mixolydian): 10 ตัวอย่าง
- **Drone/Rhythm**: 5 ตัวอย่าง

### Contemporary Hybridization (35 ตัวอย่าง)
- ผสมผสาน Motifs แบบอีสานกับ Jazz Harmony
- ใช้ Chord Progression แบบ Jazz (II-V-I, Dominant Chords)

## 🧠 โมเดล

โมเดลใช้ Architecture แบบ LSTM (Long Short-Term Memory) สำหรับการเรียนรู้ลำดับโน้ต:

**Architecture:**
- 3 LSTM Layers (512, 512, 256 units)
- Dropout Layers (0.3) เพื่อป้องกัน Overfitting
- Dense Output Layer (Softmax)

**Input:** ลำดับโน้ต 32 โน้ต (MIDI numbers)
**Output:** โน้ตถัดไป (Next Note Prediction)

## 🎵 ผลลัพธ์

โมเดลสามารถสร้างเสียงพิณได้ 3 แบบ:

1. **Conservative** (Temperature = 0.5): เสียงที่คล้ายกับ Dataset มาก
2. **Balanced** (Temperature = 1.0): สมดุลระหว่างความคล้ายและความสร้างสรรค์
3. **Creative** (Temperature = 1.5): เสียงที่มีความหลากหลายมาก

ไฟล์ผลลัพธ์จะถูกบันทึกเป็น MIDI และสามารถแปลงเป็น WAV/MP3 ได้

## 📚 เอกสารอ้างอิง

**วิทยานิพนธ์หลัก:**
- Tanarat Chaichana. (2022). *Exploring Hybridizations of Thai Music Traditions with Jazz*. Victoria University of Wellington. (วิทยานิพนธ์ปริญญาเอก)

**แนวคิดทางดนตรี:**
- **ลาย (Lai)**: สเกลพื้นฐานของดนตรีพิณอีสาน
- **ผูกกลอน (Phuk Klon)**: เทคนิคการสร้าง Motif ซ้ำๆ
- **สำเนียงอีสาน**: การเน้นจังหวะตกและจังหวะยกแบบเฉพาะ

## 🔧 ความต้องการของระบบ

**สำหรับการรันบน Google Colab:**
- บัญชี Google
- GPU (แนะนำ T4 หรือสูงกว่า)
- พื้นที่ใน Google Drive ประมาณ 100 MB

**สำหรับการรันบนเครื่องส่วนตัว:**
- Python 3.8 หขึ้นไป
- TensorFlow 2.x
- ไลบรารี: mido, pretty_midi, music21, numpy, pandas, matplotlib
- GPU (แนะนำ) หรือ CPU (ช้ากว่า)

## 📝 ไฟล์สำคัญ

### 1. Phin_Contemporary_Sound_Model_Training.ipynb
Colab Notebook หลักที่รวมทุกขั้นตอน:
- การโหลดและสำรวจ Dataset
- Preprocessing ข้อมูล
- การสร้างและเทรนโมเดล
- การสร้างเสียงพิณใหม่
- การบันทึกเป็นไฟล์ MIDI

### 2. COLAB_USAGE_GUIDE.md
คู่มือการใช้งานฉบับเต็มที่ครอบคลุม:
- ขั้นตอนการเริ่มต้นใช้งานแบบละเอียด
- การปรับแต่ง Hyperparameters
- การตีความผลลัพธ์
- การแก้ปัญหาที่พบบ่อย

### 3. analysis_summary.md
สรุปการวิเคราะห์ข้อมูลที่ครอบคลุม:
- ภาพรวมของข้อมูลที่พบ
- โครงสร้างของ Dataset
- แนวคิดหลักทางดนตรี
- Pipeline การประมวลผลข้อมูล

## 🎯 การพัฒนาต่อ

### แนวทางการปรับปรุง:

**1. โมเดล:**
- ใช้ Transformer-based Architecture
- เพิ่มการเรียนรู้ Duration และ Velocity
- ใช้ Conditional Generation

**2. Dataset:**
- เพิ่มตัวอย่างด้วย Data Augmentation
- รวบรวมเสียงพิณจริงมาทำ Transcription

**3. คุณภาพเสียง:**
- ใช้ SoundFont ที่เหมาะสม
- ทดลองใช้ WaveNet หรือ Diffusion Models

**4. Interface:**
- สร้าง Web App ด้วย Gradio/Streamlit
- เพิ่มฟีเจอร์การปรับแต่งแบบ Real-time

## 📄 License

โปรเจกต์นี้ถูกสร้างขึ้นเพื่อวัตถุประสงค์ทางการศึกษาและการวิจัย

## 🙏 กิตติกรรมประกาศ

- **Tanarat Chaichana** สำหรับวิทยานิพนธ์ที่เป็นแหล่งข้อมูลหลัก
- **Victoria University of Wellington** สำหรับการสนับสนุนการวิจัย
- **TensorFlow/Keras Team** สำหรับเครื่องมือ Deep Learning
- **Google Colab** สำหรับแพลตฟอร์มการเทรนโมเดลฟรี

---

**🎵 ขอให้สนุกกับการสร้างเสียงพิณร่วมสมัย!**

สร้างโดย Manus AI | วันที่: 1 ธันวาคม 2568
