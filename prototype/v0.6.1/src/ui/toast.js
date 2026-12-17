/** Small, accessible feedback message. */
export class Toast {
  constructor(element) {
    this.element = element;
    this.timer = null;
  }

  show(message) {
    this.element.textContent = message;
    this.element.classList.add('is-visible');
    window.clearTimeout(this.timer);
    this.timer = window.setTimeout(() => {
      this.element.classList.remove('is-visible');
    }, 3200);
  }
}
