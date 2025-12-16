document.addEventListener('DOMContentLoaded', function() {
    // Get all reply buttons
    const replyButtons = document.querySelectorAll('.reply-btn');
    
    // Add click listener to each button
    replyButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Get the comment ID from the button's data attribute
            const commentId = this.getAttribute('data-comment-id');
            
            // Find the corresponding form
            const form = document.getElementById('reply-form-' + commentId);
            
            // Toggle visibility
            if (form.style.display === 'none' || form.style.display === '') {
                form.style.display = 'block';
            } else {
                form.style.display = 'none';
            }
        });
    });
});