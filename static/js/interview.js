// Interview Specific JavaScript

class InterviewManager {
    constructor() {
        this.currentQuestionIndex = 0;
        this.totalQuestions = 0;
        this.answers = {};
        this.timeLeft = 0;
        this.timer = null;
        this.interviewId = null;
        this.questions = [];
        
        this.init();
    }

    init() {
        // Get interview data from template
        if (typeof interviewData !== 'undefined') {
            this.interviewId = interviewData.interviewId;
            this.questions = interviewData.questions;
            this.totalQuestions = this.questions.length;
            this.timeLeft = interviewData.duration * 60; // Convert to seconds
            
            this.setupTimer();
            this.setupNavigation();
            this.setupAnswerHandling();
            this.updateProgress();
            this.updateQuestionDots();
        }
        
        // Setup event listeners
        this.setupEventListeners();
    }

    setupTimer() {
        const timerElement = document.getElementById('timer');
        if (!timerElement) return;

        this.timer = setInterval(() => {
            this.timeLeft--;
            
            const minutes = Math.floor(this.timeLeft / 60);
            const seconds = this.timeLeft % 60;
            const timeString = `${minutes}:${seconds < 10 ? '0' : ''}${seconds}`;
            
            timerElement.textContent = timeString;
            
            // Add warning class when time is low
            if (this.timeLeft <= 300) { // 5 minutes
                timerElement.classList.add('timer-warning');
            }
            
            // Auto-submit when time runs out
            if (this.timeLeft <= 0) {
                this.finishInterview();
            }
        }, 1000);
    }

    setupNavigation() {
        const prevButton = document.getElementById('prev-btn');
        const nextButton = document.getElementById('next-btn');
        const finishButton = document.getElementById('finish-btn');

        if (prevButton) {
            prevButton.addEventListener('click', () => this.previousQuestion());
        }

        if (nextButton) {
            nextButton.addEventListener('click', () => this.nextQuestion());
        }

        if (finishButton) {
            finishButton.addEventListener('click', () => this.finishInterview());
        }
    }

    setupAnswerHandling() {
        // Handle MCQ options
        const mcqOptions = document.querySelectorAll('input[name="answer"]');
        mcqOptions.forEach(option => {
            option.addEventListener('change', (e) => {
                this.saveAnswer(e.target.value);
            });
        });

        // Handle text answer
        const textAnswer = document.getElementById('answer-text');
        if (textAnswer) {
            textAnswer.addEventListener('input', (e) => {
                this.saveAnswer(e.target.value);
            });
        }
    }

    setupEventListeners() {
        // Question navigation dots
        const dots = document.querySelectorAll('.question-dot');
        dots.forEach((dot, index) => {
            dot.addEventListener('click', () => this.jumpToQuestion(index));
        });

        // Before unload warning
        window.addEventListener('beforeunload', (e) => {
            if (Object.keys(this.answers).length > 0) {
                e.preventDefault();
                e.returnValue = 'Are you sure you want to leave? Your progress will be lost.';
            }
        });

        // Keyboard navigation
        document.addEventListener('keydown', (e) => {
            switch(e.key) {
                case 'ArrowLeft':
                    if (e.target.tagName !== 'TEXTAREA') {
                        e.preventDefault();
                        this.previousQuestion();
                    }
                    break;
                case 'ArrowRight':
                    if (e.target.tagName !== 'TEXTAREA') {
                        e.preventDefault();
                        this.nextQuestion();
                    }
                    break;
            }
        });
    }

    nextQuestion() {
        if (this.currentQuestionIndex < this.totalQuestions - 1) {
            this.currentQuestionIndex++;
            this.loadQuestion();
            this.updateProgress();
            this.updateNavigation();
        }
    }

    previousQuestion() {
        if (this.currentQuestionIndex > 0) {
            this.currentQuestionIndex--;
            this.loadQuestion();
            this.updateProgress();
            this.updateNavigation();
        }
    }

    jumpToQuestion(index) {
        if (index >= 0 && index < this.totalQuestions) {
            this.currentQuestionIndex = index;
            this.loadQuestion();
            this.updateProgress();
            this.updateNavigation();
        }
    }

    loadQuestion() {
        if (!this.questions || !this.questions[this.currentQuestionIndex]) return;
        
        const question = this.questions[this.currentQuestionIndex];
        const questionElement = document.getElementById('question-text');
        const optionsContainer = document.getElementById('options-container');
        
        if (questionElement) {
            questionElement.textContent = question.text;
        }
        
        if (optionsContainer) {
            optionsContainer.innerHTML = '';
            
            if (question.question_type === 'mcq') {
                this.renderMCQOptions(question.options);
            } else {
                this.renderTextAnswer();
            }
        }
        
        this.updateQuestionNumber();
        this.updateQuestionDots();
        this.loadSavedAnswer();
    }

    renderMCQOptions(options) {
        const optionsContainer = document.getElementById('options-container');
        if (!optionsContainer) return;
        
        options.forEach((option, index) => {
            const optionElement = document.createElement('div');
            optionElement.className = 'option-card';
            optionElement.innerHTML = `
                <div class="option-letter">${String.fromCharCode(65 + index)}</div>
                <div class="option-text">${option.text}</div>
                <input type="radio" name="answer" value="${option.id}" style="display: none;">
            `;
            
            optionElement.addEventListener('click', () => {
                // Remove selected class from all options
                document.querySelectorAll('.option-card').forEach(card => {
                    card.classList.remove('selected');
                });
                
                // Add selected class to clicked option
                optionElement.classList.add('selected');
                
                // Select the radio button
                const radio = optionElement.querySelector('input[type="radio"]');
                radio.checked = true;
                
                this.saveAnswer(option.id);
            });
            
            optionsContainer.appendChild(optionElement);
        });
    }

    renderTextAnswer() {
        const optionsContainer = document.getElementById('options-container');
        if (!optionsContainer) return;
        
        optionsContainer.innerHTML = `
            <textarea 
                class="text-answer" 
                id="answer-text" 
                placeholder="Type your answer here..."
            ></textarea>
        `;
        
        // Re-attach event listener
        const textAnswer = document.getElementById('answer-text');
        if (textAnswer) {
            textAnswer.addEventListener('input', (e) => {
                this.saveAnswer(e.target.value);
            });
        }
    }

    saveAnswer(answer) {
        const questionId = this.questions[this.currentQuestionIndex].id;
        this.answers[questionId] = answer;
        this.updateQuestionDots();
    }

    loadSavedAnswer() {
        const questionId = this.questions[this.currentQuestionIndex].id;
        const savedAnswer = this.answers[questionId];
        
        if (!savedAnswer) return;
        
        if (this.questions[this.currentQuestionIndex].question_type === 'mcq') {
            // Select the saved MCQ option
            const optionCards = document.querySelectorAll('.option-card');
            optionCards.forEach(card => {
                const radio = card.querySelector('input[type="radio"]');
                if (radio && radio.value == savedAnswer) {
                    card.classList.add('selected');
                    radio.checked = true;
                }
            });
        } else {
            // Fill the text answer
            const textAnswer = document.getElementById('answer-text');
            if (textAnswer) {
                textAnswer.value = savedAnswer;
            }
        }
    }

    updateProgress() {
        const progressFill = document.querySelector('.progress-bar-fill');
        const progressPercentage = document.querySelector('.progress-percentage');
        
        if (progressFill) {
            const percentage = ((this.currentQuestionIndex + 1) / this.totalQuestions) * 100;
            progressFill.style.width = `${percentage}%`;
        }
        
        if (progressPercentage) {
            progressPercentage.textContent = `${this.currentQuestionIndex + 1} of ${this.totalQuestions}`;
        }
    }

    updateQuestionNumber() {
        const questionNumber = document.getElementById('current-question');
        if (questionNumber) {
            questionNumber.textContent = this.currentQuestionIndex + 1;
        }
    }

    updateNavigation() {
        const prevButton = document.getElementById('prev-btn');
        const nextButton = document.getElementById('next-btn');
        const finishButton = document.getElementById('finish-btn');
        
        if (prevButton) {
            prevButton.disabled = this.currentQuestionIndex === 0;
        }
        
        if (nextButton && finishButton) {
            if (this.currentQuestionIndex === this.totalQuestions - 1) {
                nextButton.style.display = 'none';
                finishButton.style.display = 'inline-block';
            } else {
                nextButton.style.display = 'inline-block';
                finishButton.style.display = 'none';
            }
        }
    }

    updateQuestionDots() {
        const dots = document.querySelectorAll('.question-dot');
        dots.forEach((dot, index) => {
            dot.classList.remove('current', 'answered', 'unanswered');
            
            if (index === this.currentQuestionIndex) {
                dot.classList.add('current');
            } else if (this.answers[this.questions[index]?.id]) {
                dot.classList.add('answered');
            } else {
                dot.classList.add('unanswered');
            }
        });
    }

    async finishInterview() {
        // Stop the timer
        if (this.timer) {
            clearInterval(this.timer);
        }
        
        // Show loading state
        const finishButton = document.getElementById('finish-btn');
        if (finishButton) {
            finishButton.innerHTML = '<span class="loading-spinner"></span> Submitting...';
            finishButton.disabled = true;
        }
        
        try {
            const response = await fetch(`/api/interviews/${this.interviewId}/submit-answer/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({ answers: this.answers })
            });
            
            const data = await response.json();
            
            if (data.success) {
                // Redirect to results page
                window.location.href = `/interviews/${this.interviewId}/result/`;
            } else {
                throw new Error(data.message || 'Failed to submit interview');
            }
        } catch (error) {
            console.error('Error submitting interview:', error);
            alert('Failed to submit interview. Please try again.');
            
            // Reset button state
            if (finishButton) {
                finishButton.innerHTML = 'Finish Interview';
                finishButton.disabled = false;
            }
        }
    }

    getCSRFToken() {
        return document.querySelector('[name=csrfmiddlewaretoken]')?.value || '';
    }
}

// Results Page Functions
class ResultsManager {
    constructor() {
        this.init();
    }

    init() {
        this.setupPrintButton();
        this.setupExportButton();
        this.setupShareButton();
    }

    setupPrintButton() {
        const printButton = document.getElementById('print-results');
        if (printButton) {
            printButton.addEventListener('click', () => {
                window.print();
            });
        }
    }

    setupExportButton() {
        const exportButton = document.getElementById('export-results');
        if (exportButton) {
            exportButton.addEventListener('click', () => {
                this.exportResults();
            });
        }
    }

    setupShareButton() {
        const shareButton = document.getElementById('share-results');
        if (shareButton) {
            shareButton.addEventListener('click', () => {
                this.shareResults();
            });
        }
    }

    exportResults() {
        // Create a simple text export
        const results = {
            title: document.querySelector('.results-title')?.textContent || '',
            score: document.querySelector('.results-score')?.textContent || '',
            date: new Date().toLocaleDateString(),
            breakdown: {}
        };
        
        // Collect breakdown data
        document.querySelectorAll('.breakdown-card').forEach(card => {
            const label = card.querySelector('.breakdown-label')?.textContent || '';
            const value = card.querySelector('.breakdown-number')?.textContent || '';
            if (label && value) {
                results.breakdown[label] = value;
            }
        });
        
        // Convert to JSON and download
        const dataStr = JSON.stringify(results, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(dataBlob);
        
        const link = document.createElement('a');
        link.href = url;
        link.download = `interview-results-${Date.now()}.json`;
        link.click();
        
        URL.revokeObjectURL(url);
    }

    shareResults() {
        if (navigator.share) {
            navigator.share({
                title: 'Interview Results',
                text: `I scored ${document.querySelector('.results-score')?.textContent} on my interview!`,
                url: window.location.href
            });
        } else {
            // Fallback: copy to clipboard
            const text = `Check out my interview results: ${window.location.href}`;
            navigator.clipboard.writeText(text).then(() => {
                alert('Link copied to clipboard!');
            });
        }
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Initialize interview manager if on interview page
    if (document.querySelector('.interview-timer') || document.querySelector('.question-card')) {
        window.interviewManager = new InterviewManager();
    }
    
    // Initialize results manager if on results page
    if (document.querySelector('.results-container')) {
        window.resultsManager = new ResultsManager();
    }
    
    // Setup review navigation
    const reviewItems = document.querySelectorAll('.review-item');
    reviewItems.forEach(item => {
        item.addEventListener('click', function() {
            this.classList.toggle('expanded');
        });
    });
});