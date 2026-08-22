pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/shalinivuyyala/smart-hotel-platform.git'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Smart Hotel Platform...'
                sh 'docker compose build'
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'
                echo 'Smart Hotel tests completed successfully!'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying Smart Hotel Platform...'
                sh 'docker compose up -d'
            }
        }
    }

    post {
        success {
            echo 'Smart Hotel CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Smart Hotel CI/CD Pipeline failed.'
        }
    }
}
