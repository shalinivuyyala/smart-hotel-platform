pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Getting latest code from GitHub...'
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
                echo 'Testing Smart Hotel Platform...'
                sh 'docker compose config'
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
            echo 'Smart Hotel CI/CD completed successfully!'
        }

        failure {
            echo 'Smart Hotel CI/CD failed!'
        }
    }
}