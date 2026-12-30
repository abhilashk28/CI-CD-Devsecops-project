pipeline {
    agent any
    environment {
        SCANNER_HOME = tool 'sonarqubescanner'
    }

    stages {
        stage('CleanWS') {
            steps {
                cleanWs()
            }
        }
        stage('Code') {
            steps {
                git branch: 'main', url: 'https://github.com/abhilashk28/Python-Kuberbnetes-Project-.git'
            }
        }
        stage('Code Quality Analysis') {
            steps {
                withSonarQubeEnv('sonarqubescanner') {
                    sh '''
                        ${SCANNER_HOME}/bin/sonar-scanner \
                        -Dsonar.projectKey=python-task-tracker \
                        -Dsonar.projectName="Python Task Tracker" \
                        -Dsonar.sources=.
                    '''
                }
            }
        }
        stage('Code Build') {
            steps {
                sh """
                    sed -i 's/version = "1.0.0"/version = "1.0.${BUILD_NUMBER}"/' pyproject.toml
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --upgrade pip build twine
                    python3 -m build
                """
            }
        }
        stage('Artifact Upload') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'nexus-id',
                    usernameVariable: 'TWINE_USERNAME',
                    passwordVariable: 'TWINE_PASSWORD'
                )]) {
                    sh '''
                        . .venv/bin/activate
                        twine upload --verbose --repository-url http://34.239.177.235:8081/repository/Pythonproject/ dist/*
                    '''
                }
            }
        }
        stage ('Image Building') {
            steps {
                sh 'docker build -t kothagattuabhilash/pythonproject:app .'
                sh 'docker build -t kothagattuabhilash/pythonproject:db ./redis'
            }
        }
        stage ('Image Security Scan') {
            steps {
                sh 'trivy image kothagattuabhilash/pythonproject:app'
                sh 'trivy image kothagattuabhilash/pythonproject:db'
            }
        }
        stage ('Pushing to Registry') {
            steps {
                script {
                    withDockerRegistry(credentialsId: 'dockerhub-id') {
                        sh 'docker push kothagattuabhilash/pythonproject:app'
                        sh 'docker push kothagattuabhilash/pythonproject:db'
                    }
                }
            }
        }

    }
}
