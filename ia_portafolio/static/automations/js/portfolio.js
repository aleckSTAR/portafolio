/* Portfolio - JavaScript interactivo con tema oscuro */
/* IntersectionObserver, menú hamburguesa, validación de formulario */

document.addEventListener('DOMContentLoaded', function() {
    // Inicializar Intersection Observer para animaciones al hacer scroll
    initObserver();

    // Inicializar menú hamburguesa móvil
    initMobileMenu();

    // Configurar enlaces ancla suaves
    initSmoothLinks();

    // Validación de formulario de contacto
    initContactForm();

    // Efecto de header al hacer scroll
    initHeaderScroll();
});

/**
 * Intersection Observer para animar elementos al entrar en vista
 */
function initObserver() {
    const animatedElements = document.querySelectorAll('[data-animate]');

    if (animatedElements.length === 0) return;

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                }
            });
        },
        {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        }
    );

    animatedElements.forEach(el => observer.observe(el));
}

/**
 * Menú hamburguesa para móvil
 */
function initMobileMenu() {
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');

    if (!hamburger || !navLinks) return;

    hamburger.addEventListener('click', function() {
        navLinks.classList.toggle('active');

        // Animar las barras del hamburger
        const spans = this.querySelectorAll('span');
        spans.forEach((span, index) => {
            if (navLinks.classList.contains('active')) {
                if (index === 0) span.style.transform = 'rotate(45deg) translate(5px, 5px)';
                if (index === 1) span.style.opacity = '0';
                if (index === 2) span.style.transform = 'rotate(-45deg) translate(7px, -6px)';
            } else {
                spans.forEach(span => {
                    span.style.transform = 'none';
                    span.style.opacity = '1';
                });
            }
        });
    });

    // Cerrar menú al hacer clic en un enlace
    const links = navLinks.querySelectorAll('a');
    links.forEach(link => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('active');
            const spans = hamburger.querySelectorAll('span');
            spans.forEach(span => {
                span.style.transform = 'none';
                span.style.opacity = '1';
            });
        });
    });
}

/**
 * Enlaces ancla suaves con offset por header fijo
 */
function initSmoothLinks() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                const headerOffset = -80;
                const elementPosition = target.getBoundingClientRect().top;
                const offset = elementPosition + window.pageYOffset + headerOffset;
                window.scrollTo({
                    top: offset,
                    behavior: 'smooth'
                });
            }
        });
    });
}

/**
 * Validación de formulario de contacto y envío
 */
function initContactForm() {
    const form = document.querySelector('.contact-form form');
    if (!form) return;

    const mensajeInput = form.querySelector('textarea[name="mensaje"]');
    const botonSubmit = form.querySelector('button[type="submit"]');

    form.addEventListener('submit', function(e) {
        let valido = true;

        // Obtener valores
        const nombre = form.querySelector('input[name="nombre"]');
        const correo = form.querySelector('input[name="correo"]');
        const asunto = form.querySelector('input[name="asunto"]');

        // Limpiar mensajes previos
        const errores = form.querySelectorAll('.error');
        errores.forEach(el => el.remove());

        // Validar nombre
        if (!nombre || !nombre.value.trim()) {
            crearError(nombre, 'Por favor ingresa tu nombre');
            valido = false;
        }

        // Validar correo
        if (!correo || !correo.value.trim()) {
            crearError(correo, 'Por favor ingresa tu correo');
            valido = false;
        } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correo.value)) {
            crearError(correo, 'Por favor ingresa un correo válido');
            valido = false;
        }

        // Validar asunto
        if (!asunto || !asunto.value.trim()) {
            crearError(asunto, 'Por favor ingresa un asunto');
            valido = false;
        }

        // Validar mensaje
        if (!mensajeInput || !mensajeInput.value.trim()) {
            crearError(mensajeInput, 'Por favor ingresa un mensaje');
            valido = false;
        }

        if (valido) {
            // Mostrar estado de envío
            botonSubmit.disabled = true;
            botonSubmit.textContent = 'Enviando...';

            // Simular envío (en producción sería un fetch a un endpoint Django)
            setTimeout(() => {
                botonSubmit.textContent = 'Mensaje enviado';
                botonSubmit.style.background = '#10b981';

                // Resetear formulario después de 2 segundos
                setTimeout(() => {
                    form.reset();
                    botonSubmit.disabled = false;
                    botonSubmit.textContent = 'Enviar mensaje';
                }, 2000);
            }, 1500);
        }
    });
}

/**
 * Crear elemento de error visual
 */
function crearError(input, mensaje) {
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error';
    errorDiv.style.color = '#ff6b35';
    errorDiv.style.fontSize = '0.8rem';
    errorDiv.style.marginTop = '0.25rem';
    errorDiv.style.display = 'block';
    errorDiv.textContent = mensaje;

    input.parentElement.appendChild(errorDiv);
    input.style.borderColor = '#ff6b35';
}

/**
 * Efecto de header al hacer scroll
 */
function initHeaderScroll() {
    const header = document.querySelector('header');
    if (!header) return;

    let lastScroll = 0;

    window.addEventListener('scroll', () => {
        const currentScroll = window.pageYOffset;

        if (currentScroll > lastScroll && currentScroll > 100) {
            header.style.transform = 'translateY(-80px)';
        } else {
            header.style.transform = 'translateY(0)';
        }

        lastScroll = currentScroll;
    });
}