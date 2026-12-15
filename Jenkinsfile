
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
                    sh '''
                        chmod 600 "$SSH_KEY"
                        mkdir -p ~/.ssh
                        chmod 700 ~/.ssh

                        ssh -i "$SSH_KEY" \
                            -o StrictHostKeyChecking=accept-new \
                            -o BatchMode=yes \
                            "$SSH_USER@13.233.102.248" \
                            "echo Jenkins-to-EC2-Connection-Success"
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
                    sh '''
                        chmod 600 "$SSH_KEY"

                        ssh -i "$SSH_KEY" \
                            -o StrictHostKeyChecking=accept-new \
                            -o BatchMode=yes \
                            "$SSH_USER@13.233.102.248" \
                            "cd ~/aws-devops-capstone && git pull origin main && docker compose up -d --build && docker compose ps"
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
                    sh '''
                        chmod 600 "$SSH_KEY"

                        ssh -i "$SSH_KEY" \
                            -o StrictHostKeyChecking=accept-new \
                            -o BatchMode=yes \
                            "$SSH_USER@13.233.102.248" \
                            "curl -fsS http://127.0.0.1/health"
                    '''
                }
            }
        }
    }
}

