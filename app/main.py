from fastapi import FastAPI
app=FastAPI(
	title="AI-Based Phishing and Scam Detection System",
	description="Backend API for URL phishing detection",
	version="1.0.0"
)
@app.get("/")
def root():
	return {
		"message": "Phishing Detection API is running"
	}
@app.get("/health")
def health_check():
	return {
		"status":"healthy"
	}

