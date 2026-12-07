pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo "Build numero ${env.BUILD_NUMBER}"
                sh 'docker build -t exam-web:${BUILD_NUMBER} .'
            }
        }
        stage('Test') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt'
                sh '.venv/bin/pytest test_app.py -v --junitxml=report.xml'
            }
            post {
                always {
                    junit 'report.xml'
                }
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker compose down || true'
                sh 'docker compose up -d --build'
                sh 'sleep 5 && curl -s http://localhost:5000'
            }
        }
    }

    post {
        success { echo 'Pipeline reussi !' }
        failure { echo 'Pipeline echoue !' }
    }
}
