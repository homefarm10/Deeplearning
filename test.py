import tensorflow as tf
print("Số lượng GPU khả dụng: ", len(tf.config.list_physical_devices('GPU')))

# cách chạy cd D:\Duong\Deeplearning\Code\emotion-recognition .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
#.\.venv311\Scripts\python.exe -m uvicorn app.main:app --reload