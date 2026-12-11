
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'ShopEase CI/CD Pipeline Started'
                checkout scm
            }
        }

        stage('SSH Connection Test') {
            steps {
                withCredentials([sshUserPrivateKey(
                    credentialsId: 'ec2-ssh-key',
                    keyFileVariable: 'SSH_KEY',
                    usernameVariable: 'SSH_USER'
                )]) {
                    bat '''
                        icacls "%SSH_KEY%" /inheritance:r
                        icacls "%SSH_KEY%" /grant:r "*S-1-5-18:R"
                        ssh -i "%SSH_KEY%" -o StrictHostKeyChecking=no -o BatchMode=yes %SSH_USER%@13.233.102.248 "echo Jenkins-to-EC2-Connection-Success"
                    '''
                }
            }
        }

        stage('Deploy to EC2') {
            steps {
                withCredentials([sshUserPrivateKey(
                    credentialsId: 'ec2-ssh-key',
                    keyFileVariable: 'SSH_KEY',
                    usernameVariable: 'SSH_USER'
                )]) {
                    bat '''
                        icacls "%SSH_KEY%" /inheritance:r
                        icacls "%SSH_KEY%" /grant:r "*S-1-5-18:R"
                        ssh -i "%SSH_KEY%" -o StrictHostKeyChecking=no -o BatchMode=yes %SSH_USER%@13.233.102.248 "cd ~/aws-devops-capstone && git pull origin main && docker compose up -d --build && docker compose ps"
                    '''
                }
            }
        }

        stage('Health Check') {
            steps {
                withCredentials([sshUserPrivateKey(
                    credentialsId: 'ec2-ssh-key',
                    keyFileVariable: 'SSH_KEY',
                    usernameVariable: 'SSH_USER'
                )]) {
                    bat '''
                        icacls "%SSH_KEY%" /inheritance:r
                        icacls "%SSH_KEY%" /grant:r "*S-1-5-18:R"
                        ssh -i "%SSH_KEY%" -o StrictHostKeyChecking=no -o BatchMode=yes %SSH_USER%@13.233.102.248 "curl -fsS http://127.0.0.1/health"
                    '''
                }
            }
        }
    }
}
