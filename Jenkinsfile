
pipeline {
    agent any

    parameters {
        choice(
            name: 'BROWSER',
            choices: ['chromium', 'firefox', 'webkit'],
            description: 'Select browser for execution'
        )

        choice(
            name: 'SUITE',
            choices: ['all', 'smoke', 'ui'],
            description: 'Select test suite'
        )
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

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    echo "Creating Python virtual environment..."

                    /Library/Frameworks/Python.framework/Versions/3.12/bin/python3 -m venv --clear .venv

                    echo "Python version:"
                    .venv/bin/python --version

                    echo "Upgrading pip..."
                    .venv/bin/python -m pip install --upgrade pip

                    echo "Installing dependencies..."
                    .venv/bin/python -m pip install -r requirements.txt

                    echo "Installing Playwright browsers..."
                    .venv/bin/python -m playwright install
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    mkdir -p reports

                    echo "Selected browser: $BROWSER"
                    echo "Selected suite: $SUITE"

                    if [ "$SUITE" = "all" ]; then
                        .venv/bin/python -m pytest \
                            --junitxml=reports/junit.xml
                    else
                        .venv/bin/python -m pytest \
                            -m "$SUITE" \
                            --junitxml=reports/junit.xml
                    fi
                '''
            }
        }
    }

    post {
        always {
            echo 'Publishing test results...'

            junit(
                allowEmptyResults: true,
                testResults: 'reports/junit.xml'
            )

            archiveArtifacts(
                artifacts: 'reports/**, test-results/**',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'All selected tests passed!'
        }

        failure {
            echo 'Some tests failed. Check the console output and reports.'
        }
    }
}
