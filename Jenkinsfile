
pipeline {
    agent any

    parameters {
        choice(name: 'BROWSER', choices: ['chromium', 'firefox', 'webkit'])
        choice(name: 'SUITE', choices: ['all', 'smoke', 'ui', 'api'])
    }

    environment {
        BASE_URL = 'https://www.saucedemo.com/'
        LOGIN_TITLE = 'Swag Labs'
        LOGGED_IN_TITLE = 'Products'
        ABOUT_URL = 'https://saucelabs.com/'
        BACK_URL = 'https://www.saucedemo.com/inventory.html'
        FIRSTNAME = 'Test'
        LASTNAME = 'User'
        POSTAL = '400001'
        SUCC_STATE = 'Thank you for your order!'
    }

    stages {
        stage('Setup') {
            steps {
                sh '''
                    mkdir -p reports

                    /Library/Frameworks/Python.framework/Versions/3.12/bin/python3 -m venv .venv

                    . .venv/bin/activate

                    python --version

                    python -m pip install --upgrade pip

                    pip install -r requirements.txt

                    playwright install
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate

                    if [ "$SUITE" = "all" ]; then
                        pytest --junitxml=reports/junit.xml
                    else
                        pytest -m "$SUITE" --junitxml=reports/junit.xml
                    fi
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'

            archiveArtifacts artifacts: 'reports/**, test-results/**',
                             allowEmptyArchive: true
        }
    }
}
