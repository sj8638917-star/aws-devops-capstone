
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'ShopEase CI/CD Pipeline Started'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Build stage completed'
            }
        }

        stage('Success') {
            steps {
                echo 'ShopEase Pipeline Successful!'
            }
        }
    }
}
