#bash script

python3 -m venv venv
source venv/bin/activate
echo "Virtual environment activated."


pip install confluent-kafka
echo "Required packages installed: confluent-kafka."
freeze > requirements.txt
echo "Package list saved to requirements.txt."
echo "Setup complete. You can now use the virtual environment."

