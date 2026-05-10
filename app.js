async function init() {
    let drugData = [];
    try {
        const response = await fetch('drugs.json');
        const data = await response.json();
        drugData = data.drugs;
    } catch (e) {
        console.error("Erro ao carregar dados", e);
    }

    const searchInput = document.getElementById('drugSearch');
    const suggestions = document.getElementById('suggestions');
    const resultArea = document.getElementById('resultArea');
    const emptyState = document.getElementById('emptyState');

    searchInput.addEventListener('input', () => {
        const val = searchInput.value.toLowerCase().trim();
        suggestions.innerHTML = '';
        
        if (val.length < 2) return;

        const filtered = drugData.filter(d => 
            d.name.toLowerCase().includes(val) || 
            d.generic.toLowerCase().includes(val)
        );

        filtered.forEach(drug => {
            const div = document.createElement('div');
            div.className = 'suggestion-item';
            div.textContent = `${drug.name} (${drug.class})`;
            div.onclick = () => selectDrug(drug);
            suggestions.appendChild(div);
        });
    });

    function selectDrug(drug) {
        searchInput.value = drug.name;
        suggestions.innerHTML = '';
        emptyState.classList.add('hidden');
        resultArea.classList.remove('hidden');

        document.getElementById('drugName').textContent = drug.name;
        document.getElementById('drugClass').textContent = drug.class;

        renderInteractions('drugInteractions', drug.interactions.drug);
        renderInteractions('foodInteractions', drug.interactions.food);
    }

    function renderInteractions(elementId, list) {
        const container = document.getElementById(elementId);
        container.innerHTML = '';

        if (!list || list.length === 0) {
            container.innerHTML = '<p class="text-muted">Nenhuma interação documentada.</p>';
            return;
        }

        list.forEach(item => {
            const card = document.createElement('div');
            card.className = `interaction-card ${item.severity}`;
            card.innerHTML = `
                <span class="card-title">${item.with}</span>
                <span class="card-text">${item.effect}</span>
            `;
            container.appendChild(card);
        });
    }

    // Close suggestions when clicking outside
    document.addEventListener('click', (e) => {
        if (!e.target.closest('.search-container')) {
            suggestions.innerHTML = '';
        }
    });
}

init();