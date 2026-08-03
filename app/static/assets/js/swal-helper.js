// ============================================
// SWEETALERT2 HELPER - Reusable CRUD Functions
// ============================================

const SwalHelper = {
    /**
     * Generic confirmation dialog
     */
    confirm(options = {}) {
        const defaults = {
            title: 'Are you sure?',
            text: 'This action cannot be undone!',
            icon: 'warning',
            confirmButtonText: 'Yes, proceed!',
            cancelButtonText: 'Cancel',
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#6c757d',
            showCancelButton: true,
        };

        const config = { ...defaults, ...options };

        return Swal.fire(config);
    },

    /**
     * Delete confirmation
     */
    delete(options = {}) {
        const defaults = {
            title: 'Are you sure?',
            text: 'This action cannot be undone!',
            icon: 'warning',
            confirmButtonText: 'Yes, delete it!',
            cancelButtonText: 'Cancel',
            confirmButtonColor: '#dc3545',
            cancelButtonColor: '#6c757d',
            showCancelButton: true,
        };

        const config = { ...defaults, ...options };

        return Swal.fire(config);
    },

    /**
     * Delete with custom item name
     */
    deleteItem(itemType, itemName, callback) {
        return this.delete({
            title: `Delete ${itemType}`,
            html: `Are you sure you want to delete <strong>${itemName}</strong>?<br><br>This action cannot be undone!`,
            preConfirm: () => {
                if (callback && typeof callback === 'function') {
                    callback();
                }
                return true;
            }
        });
    },

    /**
     * Input dialog (text, textarea, etc.)
     */
    input(options = {}) {
        const defaults = {
            title: 'Enter Information',
            icon: 'question',
            input: 'text',
            inputPlaceholder: 'Enter value...',
            showCancelButton: true,
            confirmButtonText: 'Submit',
            cancelButtonText: 'Cancel',
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#6c757d',
            inputAttributes: {
                required: true,
            },
            preConfirm: (value) => {
                if (!value || value.trim() === '') {
                    Swal.showValidationMessage('This field is required');
                    return false;
                }
                return value;
            }
        };

        const config = { ...defaults, ...options };

        return Swal.fire(config);
    },

    /**
     * Reject with reason (textarea)
     */
    rejectWithReason(itemType, actionUrl, options = {}) {
        const defaults = {
            title: `Reject ${itemType}`,
            text: `Please provide a reason for rejection:`,
            icon: 'question',
            input: 'textarea',
            inputPlaceholder: 'Enter rejection reason (minimum 5 characters)...',
            showCancelButton: true,
            confirmButtonText: 'Reject',
            cancelButtonText: 'Cancel',
            confirmButtonColor: '#dc3545',
            cancelButtonColor: '#6c757d',
            inputAttributes: {
                required: true,
                minlength: 5
            },
            preConfirm: (value) => {
                if (!value || value.trim().length < 5) {
                    Swal.showValidationMessage('Please provide a reason (minimum 5 characters)');
                    return false;
                }
                return value.trim();
            }
        };

        const config = { ...defaults, ...options };

        return Swal.fire(config).then((result) => {
            if (result.isConfirmed && result.value) {
                // Submit the form with the reason
                const form = document.createElement('form');
                form.method = 'POST';
                form.action = actionUrl;

                const input = document.createElement('input');
                input.type = 'hidden';
                input.name = 'rejection_reason';
                input.value = result.value;
                form.appendChild(input);

                document.body.appendChild(form);
                form.submit();
            }
            return result;
        });
    },

    /**
     * Success notification
     */
    success(message, options = {}) {
        const defaults = {
            icon: 'success',
            title: 'Success!',
            text: message || 'Operation completed successfully.',
            timer: 3000,
            showConfirmButton: true,
            confirmButtonColor: '#28a745',
        };

        const config = { ...defaults, ...options };
        return Swal.fire(config);
    },

    /**
     * Error notification
     */
    error(message, options = {}) {
        const defaults = {
            icon: 'error',
            title: 'Error!',
            text: message || 'Something went wrong.',
            timer: 4000,
            showConfirmButton: true,
            confirmButtonColor: '#dc3545',
        };

        const config = { ...defaults, ...options };
        return Swal.fire(config);
    },

    /**
     * Warning notification
     */
    warning(message, options = {}) {
        const defaults = {
            icon: 'warning',
            title: 'Warning!',
            text: message || 'Please check your input.',
            timer: 3000,
            showConfirmButton: true,
            confirmButtonColor: '#ffc107',
        };

        const config = { ...defaults, ...options };
        return Swal.fire(config);
    },

    /**
     * Info notification
     */
    info(message, options = {}) {
        const defaults = {
            icon: 'info',
            title: 'Information',
            text: message || '',
            timer: 3000,
            showConfirmButton: true,
            confirmButtonColor: '#17a2b8',
        };

        const config = { ...defaults, ...options };
        return Swal.fire(config);
    },

    /**
     * Generic form submit with confirmation
     */
    confirmAndSubmit(formId, options = {}) {
        const defaults = {
            title: 'Are you sure?',
            text: 'This action cannot be undone!',
            icon: 'warning',
            confirmButtonText: 'Yes, proceed!',
            cancelButtonText: 'Cancel',
            confirmButtonColor: '#3085d6',
            cancelButtonColor: '#6c757d',
        };

        const config = { ...defaults, ...options };

        return Swal.fire(config).then((result) => {
            if (result.isConfirmed) {
                document.getElementById(formId).submit();
            }
        });
    },

    /**
     * Reset password confirmation
     */
    confirmReset(username, callback) {
        return this.confirm({
            title: 'Reset Password',
            html: `Are you sure you want to reset password for <strong>${username}</strong>?<br><br>A temporary password will be generated and displayed.`,
            icon: 'question',
            confirmButtonText: 'Yes, reset!',
            confirmButtonColor: '#ffc107',
            preConfirm: () => {
                if (callback && typeof callback === 'function') {
                    callback();
                }
                return true;
            }
        });
    },

    /**
     * Auto-display flash messages as SweetAlert
     */
    displayFlashMessages() {
        const messages = document.querySelectorAll('[data-swal]');
        messages.forEach(el => {
            const type = el.dataset.swal;
            const message = el.dataset.message || el.textContent;

            if (type === 'success') {
                this.success(message);
            } else if (type === 'danger' || type === 'error') {
                this.error(message);
            } else if (type === 'warning') {
                this.warning(message);
            } else {
                this.info(message);
            }
        });
    }
};

// ============================================
// CONVENIENCE FUNCTIONS (Global Scope)
// ============================================

// Delete functions
function confirmDeleteItem(itemType, itemName, formId) {
    return SwalHelper.deleteItem(itemType, itemName, () => {
        document.getElementById(formId).submit();
    });
}

function confirmDeleteForm(formId, options = {}) {
    return SwalHelper.confirmAndSubmit(formId, options);
}

// Reject functions
function confirmReject(actionUrl, itemType = 'Loan', options = {}) {
    return SwalHelper.rejectWithReason(itemType, actionUrl, options);
}

// Reset password
function confirmResetPassword(username, formId) {
    return SwalHelper.confirmReset(username, () => {
        document.getElementById(formId).submit();
    });
}

// Auto-initialize flash messages
document.addEventListener('DOMContentLoaded', function() {
    // Flash messages are handled by the flash_messages.html partial
    // This is a fallback for any inline data-swal attributes
    const swalMessages = document.querySelectorAll('[data-swal]');
    if (swalMessages.length > 0) {
        SwalHelper.displayFlashMessages();
    }
});