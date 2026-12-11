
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
                        icacls "%SSH_KEY%" /grant:r "%USERNAME%:R"
                        ssh -i "%SSH_KEY%" -o StrictHostKeyChecking=no -o BatchMode=yes %SSH_USER%@13.233.102.248 "echo Jenkins-to-EC2-Connection-Success"
                    '''
                }
            }
        }
    }
}
