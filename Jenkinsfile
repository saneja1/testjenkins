pipeline {
    triggers {
        pollSCM('H/3 * * * *')
    }
    agent any
    
    environment {
        // Docker Hub credentials
        DOCKER_HUB_CREDENTIALS = 'dockerhub-credentials'
        
        // Docker image name - CHANGE 'yourusername' to your Docker Hub username!
        DOCKER_IMAGE = 'saneja1/streamlit-app'
        
        // Image tag (using build number)
        IMAGE_TAG = "${BUILD_NUMBER}"
        
        // Container name for local deployment
        CONTAINER_NAME = 'streamlit-app'
        
        // Port mapping for local deployment
        HOST_PORT = '8502'
        CONTAINER_PORT = '8501'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code...'
                checkout scm
            }
        }
        
        stage('Build Docker Image') {
            steps {
                script {
                    echo "Building Docker image: ${DOCKER_IMAGE}:${IMAGE_TAG}"
                    sh """
                        docker build -t ${DOCKER_IMAGE}:${IMAGE_TAG} .
                        docker tag ${DOCKER_IMAGE}:${IMAGE_TAG} ${DOCKER_IMAGE}:latest
                    """
                }
            }
        }
        
        stage('Push to Docker Hub') {
            steps {
                script {
                    echo 'Pushing image to Docker Hub...'
                    withCredentials([usernamePassword(
                        credentialsId: DOCKER_HUB_CREDENTIALS,
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )]) {
                        sh """
                            echo \$DOCKER_PASS | docker login -u \$DOCKER_USER --password-stdin
                            docker push ${DOCKER_IMAGE}:${IMAGE_TAG}
                            docker push ${DOCKER_IMAGE}:latest
                        """
                    }
                }
            }
        }
        
        stage('Deploy to Kubernetes') {
            steps {
                script {
                    echo 'Deploying to Kubernetes cluster...'
                    sh """
                        # Replace IMAGE_TAG in k8s-deployment.yaml with actual tag
                        sed 's|IMAGE_TAG|${IMAGE_TAG}|g' k8s-deployment.yaml > k8s-deployment-${BUILD_NUMBER}.yaml
                        
                        # Apply the deployment
                        kubectl apply -f k8s-deployment-${BUILD_NUMBER}.yaml
                        
                        # Wait for rollout to complete
                        kubectl rollout status deployment/streamlit-app --timeout=5m
                    """
                }
            }
        }
        
        stage('Verify Kubernetes Deployment') {
            steps {
                script {
                    echo 'Verifying Kubernetes deployment...'
                    sh """
                        kubectl get deployment streamlit-app
                        kubectl get pods -l app=streamlit-app
                        kubectl get service streamlit-app-service
                    """
                    echo "Application is available on NodePort 30080"
                }
            }
        }
    }
    
    post {
        success {
            echo 'Pipeline completed successfully!'
            echo "Your app is deployed to Kubernetes and available on NodePort 30080"
        }
        failure {
            echo 'Pipeline failed!'
        }
        always {
            echo 'Cleaning up unused Docker images...'
            sh 'docker image prune -f || true'
        }
    }
}
