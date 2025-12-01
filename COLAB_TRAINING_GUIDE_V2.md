# 📚 คู่มือการใช้งาน Colab Notebook: Phin_Model_Training_V2.ipynb

Notebook นี้คือเวอร์ชันปรับปรุง (V2) สำหรับการ **เทรนโมเดลสร้างเสียงพิณร่วมสมัย** โดยเน้นการเพิ่มประสิทธิภาพการใช้ GPU และความเสถียรในการเทรน

---

## 🚀 การปรับปรุงหลักใน V2

*   **ประสิทธิภาพการใช้ GPU:** ปรับปรุงการจัดการข้อมูลและการสร้าง Sequences เพื่อให้เหมาะสมกับการเทรนบน GPU มากขึ้น
*   **สถาปัตยกรรมโมเดล:** ใช้ `BatchNormalization` และ `recurrent_dropout` เพื่อเพิ่มความเสถียรและป้องกัน Overfitting
*   **ความยืดหยุ่น:** รองรับการใช้ Dataset ที่ถูก Augment แล้ว (`phin_dataset_augmented_v2.jsonl`)

## 🛠️ ขั้นตอนการเริ่มต้นใช้งาน

### 1. การเตรียมไฟล์

1.  **อัพโหลด Notebook:** อัพโหลดไฟล์ `Phin_Model_Training_V2.ipynb` ไปยัง Google Drive ของคุณ
2.  **ตรวจสอบ Dataset:** ตรวจสอบให้แน่ใจว่าไฟล์ Dataset ที่คุณต้องการใช้ (เช่น `phin_dataset.jsonl` หรือ `phin_dataset_augmented_v2.jsonl`) อยู่ในโฟลเดอร์โปรเจกต์ของคุณใน Google Drive

### 2. การตั้งค่า Colab

1.  **เปิด Notebook:** คลิกขวาที่ไฟล์ `.ipynb` และเลือก "Open with" → "Google Colaboratory"
2.  **ตั้งค่า Runtime:** ไปที่เมนู `Runtime` → `Change runtime type` → **ต้องเลือก T4 GPU** เพื่อให้การเทรนโมเดล Deep Learning ทำงานได้อย่างรวดเร็วและมีประสิทธิภาพ

### 3. รัน Cell ทีละขั้นตอน

#### **Cell 1: Setup และ Mount Drive**

*   **วัตถุประสงค์:** ติดตั้งไลบรารีที่จำเป็น (TensorFlow, pretty_midi, tqdm) และเชื่อมต่อกับ Google Drive
*   **สิ่งที่ต้องทำ:**
    *   รัน Cell นี้
    *   **สำคัญ:** ตรวจสอบและแก้ไขตัวแปร `DRIVE_PROJECT_PATH` ให้ชี้ไปยังโฟลเดอร์โปรเจกต์ของคุณใน Google Drive อย่างถูกต้อง
    *   **สำคัญ:** แก้ไขตัวแปร `DATASET_FILENAME` ให้เป็นชื่อไฟล์ Dataset ที่คุณต้องการใช้ (เช่น `'phin_dataset_augmented_v2.jsonl'`)

#### **Cell 2: Data Preprocessing (Optimized)**

*   **วัตถุประสงค์:** โหลดข้อมูลจาก JSONL, สร้าง Vocabulary, และแปลงเป็น Sequences สำหรับการเทรน
*   **สิ่งที่ต้องทำ:**
    *   รัน Cell นี้
    *   กระบวนการนี้จะทำการ Normalize ข้อมูลอินพุตโดยอัตโนมัติ
    *   ตรวจสอบค่า `Total training patterns` ว่ามีจำนวนมากพอสำหรับการเทรน

#### **Cell 3: Model Architecture**

*   **วัตถุประสงค์:** สร้างสถาปัตยกรรมโมเดล LSTM (512-512-256 units) ที่ปรับปรุงแล้ว
*   **สิ่งที่ต้องทำ:**
    *   รัน Cell นี้
    *   ตรวจสอบ `model.summary()` เพื่อยืนยันว่าโมเดลถูกสร้างอย่างถูกต้อง

#### **Cell 4: Model Training**

*   **วัตถุประสงค์:** เริ่มกระบวนการเทรนโมเดล
*   **สิ่งที่ต้องทำ:**
    *   รัน Cell นี้
    *   **Model Checkpoint:** โมเดลจะบันทึกน้ำหนักที่ดีที่สุด (loss ต่ำสุด) ไปยัง Google Drive ในชื่อ **`phin_model_weights_v2.h5`** โดยอัตโนมัติ
    *   **Early Stopping:** โมเดลจะหยุดเทรนเองหากไม่มีการปรับปรุงใน 10 รอบ (Epochs)

#### **Cell 5: Music Generation (สร้างเสียงพิณ)**

*   **วัตถุประสงค์:** โหลดน้ำหนักโมเดลที่ดีที่สุด และใช้โมเดลในการสร้างลำดับโน้ตใหม่
*   **สิ่งที่ต้องทำ:**
    *   รัน Cell นี้
    *   โมเดลจะสร้างไฟล์ MIDI 3 เวอร์ชั่น (Conservative, Balanced, Creative) โดยใช้ค่า Temperature ที่แตกต่างกัน
    *   ไฟล์ MIDI จะถูกบันทึกไปยัง Google Drive ของคุณในชื่อ **`phin_conservative_v2.mid`**, **`phin_balanced_v2.mid`**, และ **`phin_creative_v2.mid`**

---

## 💡 ผลลัพธ์ที่ได้

*   **`phin_model_weights_v2.h5`:** ไฟล์น้ำหนักโมเดลที่ดีที่สุด
*   **ไฟล์ MIDI V2:** ไฟล์ MIDI ที่สร้างขึ้นใหม่ 3 ไฟล์

คุณสามารถใช้ไฟล์น้ำหนักโมเดลนี้ในการสร้างเสียงพิณเพิ่มเติม หรือนำไปใช้ในแอปพลิเคชันอื่น ๆ ได้ทันที
