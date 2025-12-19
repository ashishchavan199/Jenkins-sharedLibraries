def call() {
    sh 'docker rm -f $REPO || true'
    sh 'docker run -d --name $REPO -p "$PORT:$PORT" "$REPO:$TAG"'
}