@app.post("/predict")
async def predict_disease(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()
        
        # 1. Get detailed analysis from Vision model
        disease_analysis, confidence = DiseaseDetector.predict(image_bytes)

        # 2. If it's a hard error (API down), then show error
        if disease_analysis == "Detection Error":
            return {
                "disease": "System Error",
                "confidence": 0,
                "treatment": "Could not connect to the AI service. Check your API keys and internet."
            }
            
        # 3. Get treatment based on the analysis
        treatment = RecommendationEngine.get_treatment(disease_analysis)

        # We set a friendlier display name for the UI
        display_name = disease_analysis.split('.')[0] # Take the first sentence only

        return {
            "disease": display_name,
            "confidence": confidence,
            "treatment": treatment
        }
    except Exception as e:
        print(f"SERVER ERROR: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")