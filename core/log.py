import logging

logger = logging.getLogger('intipnet')
logger.setLevel(logging.DEBUG) # Tangkap semua level

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# --- HANDLER FILE (Simpan Semua) ---
file_handler = logging.FileHandler('log/intipnet.log')
file_handler.setLevel(logging.DEBUG) # File mencatat dari level DEBUG ke atas
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# --- HANDLER TERMINAL (Hanya Error) ---
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.CRITICAL)
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

logger.info("Ini hanya masuk ke FILE log")
logger.error("Ini masuk ke FILE dan muncul di TERMINAL")