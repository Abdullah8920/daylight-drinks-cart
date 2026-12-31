// Keep the pack button off until all four flavors are selected.
const flavorChoices = document.querySelectorAll('input[name="flavors"]');
const flavorCount = document.getElementById('flavor-count');
const packButton = document.getElementById('pack-submit');
const tickerGroups = document.querySelectorAll('.ticker-group');

// Fill each ticker half so the loop stays covered on wide screens too.
if (tickerGroups.length === 2) {
  const originalContent = tickerGroups[0].innerHTML;
  function fitTicker() {
    tickerGroups[0].innerHTML = originalContent;
    while (tickerGroups[0].scrollWidth < window.innerWidth + 40) {
      tickerGroups[0].insertAdjacentHTML('beforeend', originalContent);
    }
    tickerGroups[1].innerHTML = tickerGroups[0].innerHTML;
  }

  fitTicker();
  window.addEventListener('resize', fitTicker);
}

if (flavorChoices.length && flavorCount && packButton) {
  function updatePackCount() {
    const selectedCount = document.querySelectorAll('input[name="flavors"]:checked').length;
    flavorCount.textContent = selectedCount;
    packButton.disabled = selectedCount !== 4;
  }

  flavorChoices.forEach((choice) => {
    choice.addEventListener('change', updatePackCount);
  });

  updatePackCount();
}

// Rotate the home page hero and keep the three navigation dots in sync.
const heroSlides = document.querySelectorAll('.hero-slide');
const heroDots = document.querySelectorAll('.hero-dot');
const slideNumber = document.querySelector('.slide-count');
let activeHeroSlide = 0;

if (heroSlides.length > 1) {
  function showHeroSlide(index) {
    activeHeroSlide = index;

    heroSlides.forEach((slide, slideIndex) => {
      const isActive = slideIndex === activeHeroSlide;
      slide.classList.toggle('active', isActive);
      slide.setAttribute('aria-hidden', String(!isActive));
    });

    heroDots.forEach((dot, dotIndex) => {
      const isActive = dotIndex === activeHeroSlide;
      dot.classList.toggle('active', isActive);
      dot.setAttribute('aria-current', String(isActive));
    });

    if (slideNumber) {
      slideNumber.innerHTML = `0${activeHeroSlide + 1} <span>/ 0${heroSlides.length}</span>`;
    }
  }

  heroDots.forEach((dot, index) => {
    dot.addEventListener('click', () => showHeroSlide(index));
  });

  window.setInterval(() => {
    showHeroSlide((activeHeroSlide + 1) % heroSlides.length);
  }, 4000);
}
