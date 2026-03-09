import os
import uuid
from fastapi import UploadFile, HTTPException
from PIL import Image
import io

class ImageService:
    @staticmethod
    async def save_image(file: UploadFile) -> str:
        # Validate file type
        if file.content_type not in ["image/jpeg", "image/png"]:
            raise HTTPException(status_code=400, detail="Only JPG and PNG files are allowed.")
        
        # Create unique filename
        file_extension = os.path.splitext(file.filename)[1]
        filename = f"{uuid.uuid4()}{file_extension}"
        file_path = os.path.join("static/uploads", filename)
        
        # Save file
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)
            
        return file_path

    @staticmethod
    def get_image_bytes(file_path: str):
        with open(file_path, "rb") as f:
            return f.read()