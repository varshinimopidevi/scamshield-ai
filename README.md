\# ScamShield AI – WhatsApp Scam Detection System



\## 1. Project Overview



ScamShield AI is an AI-powered message detection system designed to identify potentially fraudulent, spam, and safe messages.



The application analyzes message content using a Machine Learning model and rule-based detection techniques. It provides a prediction, confidence score (where applicable), and an explanation to help users understand the result.



\## 2. Key Features



\- Real-time message analysis.

\- Classification into Safe, Spam, Scam, or Uncertain.

\- Machine Learning-based message classification.

\- Rule-based detection for suspicious patterns.

\- Confidence score and detection explanation.

\- React-based web dashboard.

\- MongoDB integration for storing recent detection history.

\- FastAPI backend with REST API endpoints.

\- Telegram bot integration.

\- Docker-based application setup.

\- Automated testing using Pytest.



\## 3. Technology Stack



| Component | Technology |

|---|---|

| Frontend | React.js, Vite |

| Backend | Python, FastAPI |

| Machine Learning | Scikit-learn, TF-IDF, Logistic Regression |

| Database | MongoDB Atlas |

| API Testing | Swagger UI, Pytest |

| Containerization | Docker, Docker Compose |

| Integration | Telegram Bot API |



\## 4. System Architecture



The application follows this workflow:



1\. The user enters a message through the React frontend.

2\. The frontend sends the message to the FastAPI backend.

3\. The backend processes the message using rule-based detection and the trained Machine Learning model.

4\. The system returns the prediction, confidence score, and reason.

5\. The detection result is stored in MongoDB.

6\. The frontend displays the result and recent detection history.



\## 5. Message Classification



The application supports four classifications:



\- \*\*Safe:\*\* Message appears to be legitimate.

\- \*\*Spam:\*\* Message contains promotional or unwanted content.

\- \*\*Scam:\*\* Message contains suspicious or potentially fraudulent content.

\- \*\*Uncertain:\*\* The model confidence is below the configured threshold, so manual review is recommended.



\## 6. Model Evaluation



The model was evaluated using a manually selected test dataset containing 12 messages.



\### Evaluation Results



| Metric | Result |

|---|---:|

| Total Test Messages | 12 |

| Correct Predictions | 10 |

| Incorrect Predictions | 2 |

| Accuracy | 83.33% |



\### Classification Results



| Category | Precision | Recall | F1-Score |

|---|---:|---:|---:|

| Safe | 1.00 | 0.75 | 0.86 |

| Spam | 1.00 | 0.75 | 0.86 |

| Scam | 1.00 | 1.00 | 1.00 |



\*\*Note:\*\* These results are based on a small, manually selected test dataset. They should not be considered representative of real-world performance. The evaluation dataset did not contain actual Uncertain examples, so that category could not be meaningfully evaluated.



\### Model Limitations



\- The evaluation dataset is small and may not represent all real-world scam messages.

\- New scam techniques may not match the existing detection patterns.

\- Some legitimate messages may be classified as Uncertain.

\- Predictions are not guaranteed to be correct.

\- Users should independently verify suspicious messages before taking action.



\## 7. Project Setup



\### Prerequisites



\- Python 3.11 or later

\- Docker Desktop

\- MongoDB Atlas account

\- Telegram Bot Token (if using Telegram integration)

\- Git



\### Environment Configuration



Create a `.env` file in the project root directory.



Add the following configuration:



```env

MONGO\_URL=your\_mongodb\_connection\_string

TELEGRAM\_BOT\_TOKEN=your\_telegram\_bot\_token

```



Replace the placeholder values with your own credentials.



\*\*Important:\*\* Never upload the `.env` file or expose database passwords and bot tokens on GitHub.



\## 8. Run the Application Using Docker



Open a terminal in the project root directory.



Build and start the application:



```bash

docker compose up --build -d

```



Check running containers:



```bash

docker compose ps

```



\### Application URLs



| Service | URL |

|---|---|

| React Frontend | http://localhost:5173 |

| FastAPI Backend | http://localhost:8000 |

| Swagger API Documentation | http://localhost:8000/docs |

| Detection History | http://localhost:8000/history |



\### Stop the Application



```bash

docker compose down

```



\## 9. API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Backend welcome endpoint |

| GET | `/health` | Health check |

| POST | `/predict` | Analyze a message |

| GET | `/history` | Retrieve recent detection history |

| POST | `/whatsapp` | WhatsApp integration endpoint |



\### Example Prediction Request



\*\*Endpoint:\*\* `POST /predict`



```json

{

&#x20; "message": "Your bank account is blocked. Share your OTP to restore access."

}

```



The API returns a prediction with the available confidence, reason, and detection method.



\## 10. Automated Testing



The project uses Pytest for backend API and Machine Learning tests.



Run the test suite inside the Docker backend container:



```bash

docker compose exec backend python -m pytest tests/ -v

```



The current test result is:



\*\*9 tests passed.\*\*



\## 11. AI Tools Usage and Manual Corrections



AI-assisted development was used to support coding, debugging, documentation, and troubleshooting.



\### Areas Where AI Assistance Was Used



\- Reviewing and improving application code.

\- Troubleshooting frontend and backend API integration.

\- Identifying errors in database initialization.

\- Supporting Docker configuration and application setup.

\- Improving test execution and project documentation.



\### Issues Identified and Manual Corrections



| Issue | Correction |

|---|---|

| Frontend API integration issues | Corrected API URL configuration and response handling. |

| Database initialization issue | Corrected the database constructor method. |

| Frontend display issues | Corrected result and history field mapping. |

| Dependency compatibility warnings | Aligned the Scikit-learn version with the saved model. |

| Docker configuration | Updated frontend API configuration and Docker Compose settings. |



AI-generated suggestions were reviewed and tested before being incorporated. Manual corrections and validation were performed to ensure the application worked as expected.



\## 12. Project Structure



```text

whatsapp-ai-bot-main/

│

├── main.py

├── model.py

├── database.py

├── train\_model.py

├── evaluate\_model.py

├── check\_model.py

├── telegram\_bot.py

├── spam\_classifier.joblib

├── requirements.txt

├── dockerfile

├── compose.yaml

├── .dockerignore

├── .gitignore

├── README.md

│

├── tests/

│   ├── test\_api.py

│   └── test\_model.py

│

└── frontend/

&#x20;   ├── src/

&#x20;   ├── package.json

&#x20;   ├── Dockerfile

&#x20;   └── vite.config.js

```



\## 13. Future Improvements



\- Expand the training dataset with more diverse scam and spam examples.

\- Improve model accuracy through further evaluation and training.

\- Add additional detection patterns for emerging scam techniques.

\- Improve user feedback and reporting functionality.

\- Enhance deployment and monitoring capabilities.



\## 14. Author



\*\*Varshini Mopidevi\*\*



LinkedIn: https://www.linkedin.com/in/varshini-mopidevi



\---



\*ScamShield AI – Helping users identify suspicious messages through Machine Learning and rule-based detection.\*