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
        stage ('Quality Gate') {
            steps {
                timeout(time: 5, unit: 'MINUTES') {
                    script {
                        def qg = waitForQualityGate()
                        echo "SonarQube Quality Gate Status: ${qg.status}"
                        if (qg.status != 'OK') {
                            error "Quality Gate Failed! Stopping Pipeline."
                        }
                        echo "Quality Gate Passed!"
                    }
                }
            }
        }
        
        stage('Build Code') {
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
                        twine upload --verbose --repository-url http://localhost:8081/repository/Pythonproject/ dist/*
                    '''
                }
            }
        }
        stage ('Build Image') {
            steps {
                sh 'docker build -t kothagattuabhilash/pythonproject:app-${BUILD_NUMBER} .'
                sh 'docker build -t kothagattuabhilash/pythonproject:db-${BUILD_NUMBER} ./redis'
            }
        }
        stage ('Image Security Scan') {
            steps {
                sh 'trivy image --severity CRITICAL --ignore-unfixed --exit-code 1 kothagattuabhilash/pythonproject:app-${BUILD_NUMBER}'
                sh 'trivy image --severity CRITICAL --ignore-unfixed --exit-code 1 kothagattuabhilash/pythonproject:db-${BUILD_NUMBER}'
            }
        }
        stage ('Pushing to Registry') {
            steps {
                script {
                    withDockerRegistry(credentialsId: 'dockerhub-id') {
                        sh 'docker push kothagattuabhilash/pythonproject:app-${BUILD_NUMBER}'
                        sh 'docker push kothagattuabhilash/pythonproject:db-${BUILD_NUMBER}'
                    }
                }
            }
        }
        stage ('Deploy to EKS') {
            steps {
                withKubeConfig(caCertificate: '', clusterName: 'ekscluster', contextName: '', credentialsId: 'k8s-token', namespace: 'dev', restrictKubeConfigAccess: false, serverUrl: 'https://A14EF26F71B5AA60CEF0A9E9247D06B2.yl4.us-east-1.eks.amazonaws.com'){
                    sh '''
                     kubectl set image deployment/appdeployment \
                     appcontainer=kothagattuabhilash/pythonproject:app-${BUILD_NUMBER} \
                     -n dev
                     kubectl rollout status deployment/appdeployment -n dev
                     kubectl rollout status statefulset/dbdeployment -n dev
                    ''' 
                }
            }
        }
    }
}
