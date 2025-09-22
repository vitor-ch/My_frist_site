function showModal(message) {
    const modal = document.getElementById('modal');
    const modalMessage = document.getElementById('modal-message');
    modalMessage.textContent = message; // Insere a mensagem dinâmica
    modal.style.display = 'flex'; // Exibe o modal
}

function closeModal() {
    const modal = document.getElementById('modal');
    modal.style.display = 'none'; // Esconde o modal
}
function showModal(message) {
    // Cria o modal dinamicamente
    const modal = document.createElement('div');
    modal.style.position = 'fixed';
    modal.style.top = '0';
    modal.style.left = '0';
    modal.style.width = '100%';
    modal.style.height = '100%';
    modal.style.backgroundColor = 'rgba(0, 0, 0, 0.5)';
    modal.style.display = 'flex';
    modal.style.justifyContent = 'center';
    modal.style.alignItems = 'center';
    modal.style.zIndex = '1000';

    // Cria o conteúdo do modal
    const modalContent = document.createElement('div');
    modalContent.style.backgroundColor = '#5B5B5B';
    modalContent.style.padding = '40px';
    modalContent.style.borderRadius = '12px';

    // Estilos do texto dentro do modal
    modalContent.style.color = 'white'; // Cor do texto
    modalContent.style.textAlign = 'center'; // Centralizar o texto
    modalContent.style.fontSize = '20px'; // Tamanho padrão da fonte
    modalContent.style.fontFamily = 'Open Sans, sans-serif'; // Fonte padrão
    modalContent.style.lineHeight = '1.6'; // Espaçamento entre linhas

    // Conteúdo do modal
    modalContent.innerHTML = `
        <p>${message}</p>
        <button 
            onclick="closeModal(this)" 
            style="margin-top: 20px; padding: 10px 20px; border: none; background-color: #FF6F61; color: white; border-radius: 8px; cursor: pointer; font-size: 16px;">
            Fechar
        </button>
    `;

    // Adiciona o conteúdo ao modal
    modal.appendChild(modalContent);

    // Adiciona o modal ao body
    document.body.appendChild(modal);
}

function closeModal(button) {
    const modal = button.parentElement.parentElement;
    document.body.removeChild(modal);
}
let currentIndex = 0;

function showSlide(index) {
    const slider = document.querySelector('.slider');
    const slides = document.querySelectorAll('.slider img');
    const totalSlides = slides.length;

    // Verifica os limites para loop contínuo
    if (index >= totalSlides) {
        currentIndex = 0;
    } else if (index < 0) {
        currentIndex = totalSlides - 1;
    } else {
        currentIndex = index;
    }

    // Desloca o slider para mostrar a imagem correta
    const slideWidth = slides[currentIndex].clientWidth;
    slider.style.transform = `translateX(-${currentIndex * slideWidth}px)`;
}

function nextSlide() {
    showSlide(currentIndex + 1);
}

function prevSlide() {
    showSlide(currentIndex - 1);
}

// Ajusta o tamanho ao carregar a página
window.onload = () => showSlide(0);