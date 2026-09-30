/* =========================================================
   01_number_systems.js
   PDF Download & Print Handler for GATE CSE Notes
   ========================================================= */

(function() {
    'use strict';

    /**
     * Triggers the browser's print dialog, which allows the user
     * to "Save as PDF". The CSS includes @media print rules to
     * hide the download button and clean up the layout.
     */
    function downloadPDF() {
        // Small delay to ensure MathJax has finished rendering
        // (especially useful if user clicks immediately after load)
        setTimeout(function() {
            window.print();
        }, 300);
    }

    /**
     * Waits for MathJax to finish typesetting before allowing
     * the PDF button to be fully functional. If MathJax is
     * already ready, it calls the callback immediately.
     */
    function whenMathJaxReady(callback) {
        if (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise) {
            window.MathJax.startup.promise.then(callback).catch(callback);
        } else if (window.MathJax && window.MathJax.typesetPromise) {
            // Fallback for older MathJax v3 configurations
            window.MathJax.typesetPromise().then(callback).catch(callback);
        } else {
            // MathJax not detected — just run the callback
            callback();
        }
    }

    /**
     * Initializes the PDF button once the DOM is fully loaded.
     */
    function init() {
        var btn = document.getElementById('download-pdf-btn');
        if (!btn) return;

        // Attach click handler
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            downloadPDF();
        });

        // Optional: Add a subtle pulse animation to draw attention
        btn.style.animation = 'none';

        // Add keyboard shortcut hint in title
        btn.title = 'Click to save this page as a PDF (Ctrl+P / Cmd+P)';

        // Ensure MathJax is done before the button is truly "ready"
        whenMathJaxReady(function() {
            btn.classList.add('ready');
            btn.textContent = '📄 Download as PDF';
        });
    }

    // Run initialization when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    // Optional: Expose a global function for manual triggering
    window.downloadNumberSystemsPDF = downloadPDF;

})();