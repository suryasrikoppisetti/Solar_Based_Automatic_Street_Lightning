# Solar_Based_Automatic_Street_Lightning
Solar-Based Automatic Street Lighting is a smart system that uses machine learning and solar energy to optimize streetlight brightness. It analyzes environmental factors like solar radiation, temperature, traffic intensity, and battery level to adjust lighting dynamically, reducing energy consumption, extending battery life.
 Project Overview:
     This project presents a Smart Solar-Based Automatic Street Lighting System that uses machine learning to optimize streetlight brightness. The system analyzes environmental conditions such as solar radiation, temperature, cloud cover, traffic intensity, and battery level to determine the optimal brightness required for street lighting.

By dynamically adjusting brightness levels, the system helps reduce energy consumption, extend battery life, and minimize carbon emissions. The project demonstrates how AI and renewable energy technologies can be combined to support sustainable and smart city infrastructure.

 Key Features:
	•	Predicts optimal streetlight brightness using Machine Learning
	•	Uses solar radiation and weather data to estimate energy availability
	•	Monitors battery level and traffic intensity
	•	Displays results through an interactive Streamlit dashboard
	•	Calculates energy savings and CO₂ emission reduction
	•	Supports energy-efficient and sustainable street lighting

 Machine Learning Model:

     The system uses a Random Forest Regression model to predict the brightness level of streetlights based on environmental and system parameters.

Random Forest was chosen because it can effectively model nonlinear relationships between variables such as solar radiation, traffic intensity, and battery levels.

Technologies Used:
	•	Python
	•	Pandas
	•	NumPy
	•	Scikit-learn
	•	Streamlit
	•	Plotly
	•	Open-Meteo API

System Workflow:
	1.	Collect historical weather data using the Open-Meteo API
	2.	Process the dataset and engineer features (hour, month, night indicator)
	3.	Estimate solar energy generation
	4.	Train a machine learning model to predict brightness levels
	5.	Deploy the model through a Streamlit dashboard
	6.	Display brightness prediction, battery status, energy savings, and CO₂ reduction

Dashboard Features:

The Streamlit dashboard displays:
	•	Recommended streetlight brightness level
	•	Battery status
	•	Traffic intensity
	•	Energy saved
	•	CO₂ emission reduction

This helps demonstrate the environmental benefits of intelligent street lighting systems.

Impact:
This system helps:
	•	Reduce unnecessary energy consumption
	•	Lower carbon emissions
	•	Extend solar battery lifespan
	•	Promote renewable energy solutions
	•	Support smart city infrastructure

 Future Improvements
	•	Integration with IoT sensors for real-time traffic detection
	•	Real-time weather data integration
	•	Deployment with actual solar streetlight hardware

  How to run:
  Step1:pip install -r requirements.txt
  Step2:python main.py
  Step3:streamlit run src/app.py
