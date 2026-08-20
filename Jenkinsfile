pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/shalinivuyyala/smart-hotel-platform.git'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Smart Hotel Platform'
            }
        }

        stage('Test') {
            steps {
                echo 'Testing Smart Hotel Platform'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }
        failure {
            echo 'CI/CD Pipeline failed!'
        }
    }
}
