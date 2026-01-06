pipeline {
    agent any
    
    environment {
        // Docker Hub credentials ID (you'll need to add this in Jenkins)
        DOCKER_HUB_CREDENTIALS = 'dockerhub-credentials'
        
        // Docker image name - change 'yourusername' to your Docker Hub username
        DOCKER_IMAGE = 'yourusername/streamlit-app'
        
        // Image tag (using build number)
        IMAGE_TAG = "${BUILD_NUMBER}"
        
        // Container name
        CONTAINER_NAME = 'streamlit-app'
        
        // Port mapping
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
        
        stage('Stop Old Container') {
            steps {
                script {
                    echo 'Stopping old container if exists...'
                    sh """
                        docker stop ${CONTAINER_NAME} || true
                        docker rm ${CONTAINER_NAME} || true
                    """
                }
            }
        }
        
        stage('Deploy Container') {
            steps {
                script {
                    echo "Deploying container on port ${HOST_PORT}..."
                    sh """
                        docker run -d \
                            --name ${CONTAINER_NAME} \
                            -p ${HOST_PORT}:${CONTAINER_PORT} \
                            --restart unless-stopped \
                            ${DOCKER_IMAGE}:latest
                    """
                }
            }
        }
        
        stage('Verify Deployment') {
            steps {
                script {
                    echo 'Verifying deployment...'
                    sh """
                        sleep 5
                        docker ps | grep ${CONTAINER_NAME}
                    """
                    echo "Application is running on http://localhost:${HOST_PORT}"
                }
            }
        }
    }
    
    post {
        success {
            echo 'Pipeline completed successfully!'
            echo "Your app is available at: http://localhost:${HOST_PORT}"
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
