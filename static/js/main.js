let board = new Array(36).fill(0);
let currentTurn = 1; // En pvp: 1 = Jugador 1, 2 = Jugador 2. En IA: 1 = Humano, 2 = IA.
let gameOver = false;

const boardEl = document.getElementById('board');
const statusEl = document.getElementById('status-message');
const resetBtn = document.getElementById('reset-btn');
const modeSelect = document.getElementById('mode-select');

// Métricas en tiempo real
const metricTime = document.getElementById('metric-time');
const metricNodes = document.getElementById('metric-nodes');
const metricMode = document.getElementById('metric-mode');

// Modal de Benchmark
const benchmarkBtn = document.getElementById('benchmark-btn');
const benchmarkModal = document.getElementById('benchmark-modal');
const closeBmBtn = document.getElementById('close-bm');

// Elementos del Visualizador del Árbol de Juego Minimax
const treeViewport = document.getElementById('tree-viewport');
const treeSvg = document.getElementById('tree-svg');
const zoomVal = document.getElementById('zoom-val');
const zoomInBtn = document.getElementById('zoom-in-btn');
const zoomOutBtn = document.getElementById('zoom-out-btn');
const zoomResetBtn = document.getElementById('zoom-reset-btn');
const gameNodesCount = document.getElementById('game-nodes-count');
const viewOptimalBtn = document.getElementById('view-optimal-btn');
const viewFullBtn = document.getElementById('view-full-btn');

const movesGrid = document.getElementById('moves-grid');
const treeInorder = document.getElementById('tree-inorder');
const treeBreadth = document.getElementById('tree-breadth');

// Estado interno del visualizador
let currentGameTreeData = null;
let currentViewMode = 'optimal'; // 'optimal' o 'full'
let expandedColumn = null;       // Columna de Nivel 1 expandida

// Estado de Pan & Zoom
let zoomScale = 1.0;
let panX = 0;
let panY = 0;
let isPanning = false;
let startPanX = 0;
let startPanY = 0;

function initBoard() {
    boardEl.innerHTML = '';
    for (let r = 0; r < 6; r++) {
        for (let c = 0; c < 6; c++) {
            const cell = document.createElement('div');
            cell.classList.add('cell');
            cell.dataset.col = c;
            cell.addEventListener('click', () => handleCellClick(c));
            boardEl.appendChild(cell);
        }
    }
    updateBoardUI();
}

function updateBoardUI() {
    const cells = boardEl.children;
    for (let i = 0; i < 36; i++) {
        cells[i].className = 'cell';
        if (board[i] === 1) cells[i].classList.add('player1');
        if (board[i] === 2) cells[i].classList.add('player2');
    }
}

async function handleCellClick(col) {
    if (gameOver) return;

    const mode = modeSelect ? modeSelect.value : 'minimax';

    // ==========================================
    // MODO 1: HUMANO VS HUMANO (PVP)
    // ==========================================
    if (mode === 'pvp') {
        const activePlayer = currentTurn;
        let response = await fetch('/api/human-move', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ board, col, player: activePlayer })
        });
        let data = await response.json();

        if (!data.success) {
            return;
        }

        board = data.board;
        updateBoardUI();

        if (metricTime) metricTime.innerText = '-';
        if (metricNodes) metricNodes.innerText = '-';
        if (metricMode) metricMode.innerText = 'Humano vs Humano';

        // Actualizar el árbol de decisiones para la nueva posición
        fetchTreeData(board);

        if (data.win) {
            endGame(activePlayer === 1 ? '¡Ganó el Jugador 1 (Rojo)!' : '¡Ganó el Jugador 2 (Amarillo)!');
            return;
        }
        if (data.draw) {
            endGame('¡Empate!');
            return;
        }

        currentTurn = activePlayer === 1 ? 2 : 1;
        statusEl.innerText = currentTurn === 1 ? 'Turno: Jugador 1 (Rojo)' : 'Turno: Jugador 2 (Amarillo)';
        return;
    }

    // ==========================================
    // MODOS CON IA: MINIMAX O MACHINE LEARNING
    // ==========================================
    if (currentTurn !== 1) return;

    // 1. Turno Humano (Jugador 1 - Rojo)
    let response = await fetch('/api/human-move', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ board, col, player: 1 })
    });
    let data = await response.json();

    if (!data.success) {
        return;
    }

    board = data.board;
    updateBoardUI();

    if (data.win) {
        endGame('¡Ganaste! (Humano)');
        fetchTreeData(board);
        return;
    }
    if (data.draw) {
        endGame('¡Empate!');
        fetchTreeData(board);
        return;
    }

    // 2. Turno IA (Jugador 2 - Amarillo)
    currentTurn = 2;
    statusEl.innerText = 'IA pensando...';

    let endpoint = '/api/minimax-move';
    let modeLabel = 'Minimax (Backtracking)';

    if (mode === 'ml') {
        endpoint = '/api/ml-move';
        modeLabel = 'DecisionTreeClassifier';
    }

    response = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ board })
    });

    data = await response.json();
    board = data.board;
    updateBoardUI();

    if (metricTime && data.time_ms !== undefined) metricTime.innerText = `${data.time_ms} ms`;
    if (metricNodes && data.nodes !== undefined) metricNodes.innerText = data.nodes;
    if (metricMode) metricMode.innerText = modeLabel;

    if (data.tree_data) {
        renderFullTreeData(data.tree_data);
    } else {
        fetchTreeData(board);
    }

    if (data.win) {
        endGame('La IA ha ganado.');
        return;
    }
    if (data.draw) {
        endGame('¡Empate!');
        return;
    }

    currentTurn = 1;
    statusEl.innerText = 'Tu turno (Rojo)';
}

function endGame(msg) {
    gameOver = true;
    statusEl.innerText = msg;
}

function resetGame() {
    board = new Array(36).fill(0);
    currentTurn = 1;
    gameOver = false;

    const mode = modeSelect ? modeSelect.value : 'minimax';
    if (mode === 'pvp') {
        statusEl.innerText = 'Turno: Jugador 1 (Rojo)';
        if (metricMode) metricMode.innerText = 'Humano vs Humano';
    } else if (mode === 'ml') {
        statusEl.innerText = 'Tu turno (Rojo)';
        if (metricMode) metricMode.innerText = 'DecisionTreeClassifier';
    } else {
        statusEl.innerText = 'Tu turno (Rojo)';
        if (metricMode) metricMode.innerText = 'Minimax (Backtracking)';
    }

    if (metricTime) metricTime.innerText = '- ms';
    if (metricNodes) metricNodes.innerText = '-';
    initBoard();
    resetView();
    fetchTreeData(board);
}

// ==========================================================
// MOTOR DEL ÁRBOL DE JUEGOS MINIMAX (MINI TABLEROS 6x6)
// ==========================================================

async function fetchTreeData(boardState) {
    try {
        const resp = await fetch('/api/tree-data', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ board: boardState })
        });
        const data = await resp.json();
        if (data && data.tree_data) {
            renderFullTreeData(data.tree_data);
        }
    } catch (err) {
        console.error('Error al obtener datos del árbol:', err);
    }
}

function renderFullTreeData(treeData) {
    if (!treeData) return;
    currentGameTreeData = treeData;

    // Columna por defecto para expandir: la mejor jugada
    if (expandedColumn === null || !treeData.jugadas.some(j => j.columna === expandedColumn)) {
        expandedColumn = treeData.mejor_col;
    }

    // 1. Tarjetas de posibles jugadas
    if (movesGrid && treeData.jugadas) {
        movesGrid.innerHTML = '';
        treeData.jugadas.forEach(j => {
            const card = document.createElement('div');
            card.classList.add('move-card');
            if (j.es_mejor) card.classList.add('is-best');

            let tag = 'Normal';
            if (j.puntaje >= 950) tag = '🏆 Victoria';
            else if (j.puntaje >= 850) tag = '🛡️ Bloqueo';
            else if (j.es_mejor) tag = '⭐ Óptimo';

            const sign = j.puntaje > 0 ? '+' : '';
            card.innerHTML = `
                <div class="mc-col">Col ${j.columna}</div>
                <div class="mc-score">${sign}${j.puntaje}</div>
                <small style="font-size: 0.65rem; color: ${j.es_mejor ? '#34d399' : '#94a3b8'};">${tag}</small>
            `;
            // Clic en la tarjeta enfoca / expande esa rama en el árbol
            card.addEventListener('click', () => {
                expandedColumn = j.columna;
                drawGameTree();
            });
            movesGrid.appendChild(card);
        });
    }

    // 2. Recorridos
    if (treeInorder) {
        if (treeData.in_orden && treeData.in_orden.length > 0) {
            treeInorder.innerText = treeData.in_orden
                .map(item => `Col ${item.col} (${item.pts})`)
                .join('  →  ');
        } else {
            treeInorder.innerText = '--';
        }
    }

    if (treeBreadth) {
        if (treeData.amplitud && treeData.amplitud.length > 0) {
            treeBreadth.innerText = treeData.amplitud
                .map(item => `Col ${item.col} (${item.pts})`)
                .join('  →  ');
        } else {
            treeBreadth.innerText = '--';
        }
    }

    // 3. Renderizar el Árbol de Juego Minimax en el lienzo SVG
    drawGameTree();
}

/**
 * Dibuja el Árbol de Juego Minimax jerárquico con mini tableros 6x6.
 */
function drawGameTree() {
    if (!treeSvg || !currentGameTreeData || !currentGameTreeData.game_tree) return;

    const gameTree = currentGameTreeData.game_tree.tree;
    if (!gameTree) return;

    const rootX = 350;
    const rootY = 55;
    const level1Y = 185;
    const level2Y = 335;

    let totalRenderedNodes = 1; // Contando la raíz
    let edgesSvg = '';
    let nodesSvg = '';

    // ==========================================
    // 1. NODO RAÍZ (Nivel 0: MAX - Turno IA)
    // ==========================================
    nodesSvg += renderMiniBoardSvg(gameTree, rootX, rootY, false, 'root');

    // ==========================================
    // 2. NODOS DE NIVEL 1 (MIN: Decisiones de IA)
    // ==========================================
    const level1Children = gameTree.children || [];
    const countL1 = level1Children.length;
    const startX1 = countL1 > 1 ? 100 : rootX;
    const stepX1 = countL1 > 1 ? 500 / (countL1 - 1) : 0;

    level1Children.forEach((child1, idx1) => {
        totalRenderedNodes++;
        const c1X = countL1 > 1 ? startX1 + idx1 * stepX1 : rootX;
        const c1Y = level1Y;
        child1._x = c1X;
        child1._y = c1Y;

        // Rama desde la Raíz hacia Nivel 1
        const isOptimalEdge = child1.is_best;
        edgesSvg += `
            <line x1="${rootX}" y1="${rootY + 27}" x2="${c1X}" y2="${c1Y - 27}" 
                  class="tree-edge-line ${isOptimalEdge ? 'is-best' : ''}" />
        `;

        // Renderizar mini tablero de Nivel 1
        const isExpanded = (child1.col === expandedColumn);
        nodesSvg += renderMiniBoardSvg(child1, c1X, c1Y, isExpanded, `c1_${child1.col}`);

        // ==========================================
        // 3. NODOS DE NIVEL 2 (MAX: Respuestas rival)
        // ==========================================
        const shouldShowLevel2 = (currentViewMode === 'full') || (isExpanded);
        const level2Children = child1.children || [];

        if (shouldShowLevel2 && level2Children.length > 0) {
            const countL2 = level2Children.length;
            // Distribución de hijos de Nivel 2
            let startX2 = c1X - ((countL2 - 1) * 75) / 2;
            const stepX2 = 75;

            // En modo 'full', espaciado proporcional global
            if (currentViewMode === 'full') {
                const blockWidth = 500 / countL1;
                startX2 = c1X - (blockWidth * 0.45);
            }

            level2Children.forEach((child2, idx2) => {
                totalRenderedNodes++;
                const c2X = currentViewMode === 'full' 
                    ? startX2 + (idx2 * (stepX2 * 0.9)) 
                    : startX2 + idx2 * stepX2;
                const c2Y = level2Y;

                // Línea conectora
                const isBestGrandchild = child1.is_best && child2.is_best;
                edgesSvg += `
                    <line x1="${c1X}" y1="${c1Y + 27}" x2="${c2X}" y2="${c2Y - 27}" 
                          class="tree-edge-line ${isBestGrandchild ? 'is-best' : ''}" />
                `;

                nodesSvg += renderMiniBoardSvg(child2, c2X, c2Y, false, `c2_${child1.col}_${child2.col}`);
            });
        }
    });

    if (gameNodesCount) {
        gameNodesCount.innerText = totalRenderedNodes;
    }

    // Líneas guía horizontales punteadas para los niveles MAX y MIN (idéntico a la referencia)
    const guideLines = `
        <line x1="-2000" y1="${rootY}" x2="4000" y2="${rootY}" stroke="#334155" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6" />
        <text x="20" y="${rootY + 4}" fill="#38bdf8" font-size="12" font-weight="800" font-family="'Inter', sans-serif">MAX</text>

        <line x1="-2000" y1="${level1Y}" x2="4000" y2="${level1Y}" stroke="#334155" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6" />
        <text x="20" y="${level1Y + 4}" fill="#f87171" font-size="12" font-weight="800" font-family="'Inter', sans-serif">MIN</text>

        <line x1="-2000" y1="${level2Y}" x2="4000" y2="${level2Y}" stroke="#334155" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6" />
        <text x="20" y="${level2Y + 4}" fill="#38bdf8" font-size="12" font-weight="800" font-family="'Inter', sans-serif">MAX</text>
    `;


    // Filtros de brillo
    const defs = `
        <defs>
            <filter id="glow-gold" x="-50%" y="-50%" width="200%" height="200%">
                <feDropShadow dx="0" dy="0" stdDeviation="4" flood-color="#f59e0b" flood-opacity="0.9" />
            </filter>
        </defs>
    `;

    // Grupo transformable para Pan & Zoom
    treeSvg.innerHTML = `
        ${defs}
        <g id="tree-canvas-group" transform="translate(${panX}, ${panY}) scale(${zoomScale})">
            ${guideLines}
            ${edgesSvg}
            ${nodesSvg}
        </g>
    `;

    attachNodeClickEvents();
}

/**
 * Genera el SVG de un mini tablero 6x6 con sus fichas y etiquetas idéntico a la referencia.
 */
function renderMiniBoardSvg(node, x, y, isExpanded, uniqueId) {
    const isBest = node.is_best;
    const boardArr = node.board || [];
    const scoreVal = node.score !== undefined ? node.score : 0;
    const sign = scoreVal > 0 ? '+' : '';
    const badgeType = scoreVal > 0 ? 'badge-plus' : (scoreVal < 0 ? 'badge-minus' : 'badge-equal');
    const badgeText = scoreVal > 0 ? '+' : (scoreVal < 0 ? '-' : '=');

    // Generar las 36 casillas del tablero 6x6
    let cellsSvg = '';
    const boardSize = 52;
    const cellSize = boardSize / 6; // ~8.6px
    const radius = 2.8;

    for (let r = 0; r < 6; r++) {
        for (let c = 0; c < 6; c++) {
            const val = boardArr[r * 6 + c] || 0;
            let fillColor = '#0f172a'; // vacío
            if (val === 1) fillColor = '#ef4444'; // Humano (Rojo)
            if (val === 2) fillColor = '#eab308'; // IA (Amarillo)

            const cx = (x - boardSize / 2) + (c * cellSize) + (cellSize / 2);
            const cy = (y - boardSize / 2) + (r * cellSize) + (cellSize / 2);

            cellsSvg += `<circle cx="${cx}" cy="${cy}" r="${radius}" fill="${fillColor}" />`;
        }
    }

    // Marco del mini tablero
    const rectX = x - boardSize / 2;
    const rectY = y - boardSize / 2;
    const colLabel = node.col !== null && node.col !== undefined ? `Col ${node.col}` : 'Inicial';

    return `
        <g class="mini-board-group ${isBest ? 'is-best' : ''} ${isExpanded ? 'is-expanded' : ''}" 
           data-col="${node.col !== null ? node.col : ''}" 
           data-id="${uniqueId}">
            <!-- Fondo del tablero 6x6 (Azul clásico Conecta 4) -->
            <rect x="${rectX}" y="${rectY}" width="${boardSize}" height="${boardSize}" class="mini-board-rect" />
            
            <!-- Casillas 6x6 con fichas rojas y amarillas -->
            ${cellsSvg}

            <!-- Insignia circular de evaluación (+ / - / =) en la esquina superior derecha -->
            <circle cx="${rectX + boardSize}" cy="${rectY}" r="7" class="${badgeType}" />
            <text x="${rectX + boardSize}" y="${rectY + 3.2}" font-size="9" font-weight="800" fill="#ffffff" text-anchor="middle">${badgeText}</text>

            <!-- Puntuación heurística v = score debajo del tablero -->
            <text x="${x}" y="${rectY + boardSize + 13}" font-size="9.5" font-weight="700" fill="#f8fafc" text-anchor="middle">v = ${scoreVal}</text>
            <text x="${x}" y="${rectY + boardSize + 23}" font-size="8.5" font-weight="600" fill="#94a3b8" text-anchor="middle">${colLabel}</text>

            <title>${colLabel} | Heurística: ${scoreVal}&#10;${isBest ? '⭐ Jugada Óptima Elegida' : ''}&#10;Haz clic para expandir/colapsar rama</title>
        </g>
    `;
}

/**
 * Permite hacer clic en cualquier mini tablero para expandir sus hijos de Nivel 2.
 */
function attachNodeClickEvents() {
    const nodeGroups = treeSvg.querySelectorAll('.mini-board-group');
    nodeGroups.forEach(grp => {
        grp.addEventListener('click', (e) => {
            e.stopPropagation();
            const col = grp.getAttribute('data-col');
            if (col !== '' && col !== null && col !== undefined) {
                const cInt = parseInt(col);
                expandedColumn = (expandedColumn === cInt && currentViewMode === 'optimal') ? null : cInt;
                drawGameTree();
            }
        });
    });
}

// ==========================================
// CONTROL DE PAN & ZOOM (Arrastre y Rueda)
// ==========================================

function applyTransform() {
    const group = document.getElementById('tree-canvas-group');
    if (group) {
        group.setAttribute('transform', `translate(${panX}, ${panY}) scale(${zoomScale})`);
    }
    if (zoomVal) {
        zoomVal.innerText = `${Math.round(zoomScale * 100)}%`;
    }
}

function setZoom(newScale, focalX = null, focalY = null) {
    newScale = Math.max(0.35, Math.min(2.5, newScale));
    if (focalX !== null && focalY !== null && treeViewport) {
        const rect = treeViewport.getBoundingClientRect();
        const mouseX = focalX - rect.left;
        const mouseY = focalY - rect.top;
        panX = mouseX - (mouseX - panX) * (newScale / zoomScale);
        panY = mouseY - (mouseY - panY) * (newScale / zoomScale);
    }
    zoomScale = newScale;
    applyTransform();
}

function resetView() {
    zoomScale = 1.0;
    panX = 0;
    panY = 0;
    applyTransform();
}

if (treeViewport) {
    treeViewport.addEventListener('mousedown', (e) => {
        isPanning = true;
        startPanX = e.clientX - panX;
        startPanY = e.clientY - panY;
    });

    window.addEventListener('mousemove', (e) => {
        if (!isPanning) return;
        panX = e.clientX - startPanX;
        panY = e.clientY - startPanY;
        applyTransform();
    });

    window.addEventListener('mouseup', () => {
        isPanning = false;
    });

    treeViewport.addEventListener('wheel', (e) => {
        e.preventDefault();
        const factor = e.deltaY < 0 ? 1.12 : 0.89;
        setZoom(zoomScale * factor, e.clientX, e.clientY);
    }, { passive: false });
}

if (zoomInBtn) zoomInBtn.addEventListener('click', () => setZoom(zoomScale * 1.2));
if (zoomOutBtn) zoomOutBtn.addEventListener('click', () => setZoom(zoomScale / 1.2));
if (zoomResetBtn) zoomResetBtn.addEventListener('click', resetView);

// Alternar entre Rama Óptima y Árbol Completo
if (viewOptimalBtn && viewFullBtn) {
    viewOptimalBtn.addEventListener('click', () => {
        currentViewMode = 'optimal';
        viewOptimalBtn.classList.add('active');
        viewFullBtn.classList.remove('active');
        drawGameTree();
    });

    viewFullBtn.addEventListener('click', () => {
        currentViewMode = 'full';
        viewFullBtn.classList.add('active');
        viewOptimalBtn.classList.remove('active');
        drawGameTree();
    });
}

if (resetBtn) {
    resetBtn.addEventListener('click', resetGame);
}

if (modeSelect) {
    modeSelect.addEventListener('change', resetGame);
}

// Modal Benchmark
if (benchmarkBtn) {
    benchmarkBtn.addEventListener('click', async () => {
        benchmarkModal.classList.remove('hidden');
        benchmarkBtn.disabled = true;
        document.getElementById('bm-mm-time').innerText = '...';
        document.getElementById('bm-ml-time').innerText = '...';

        try {
            const resp = await fetch('/api/benchmark');
            const data = await resp.json();
            document.getElementById('bm-mm-time').innerText = data.minimax_time_ms;
            document.getElementById('bm-mm-nodes').innerText = data.minimax_avg_nodes;
            document.getElementById('bm-ml-time').innerText = data.ml_time_ms;
        } catch (err) {
            console.error('Error benchmark:', err);
        }
        benchmarkBtn.disabled = false;
    });
}

if (closeBmBtn) {
    closeBmBtn.addEventListener('click', () => {
        benchmarkModal.classList.add('hidden');
    });
}

// Cerrar modal haciendo clic fuera
window.addEventListener('click', (e) => {
    if (e.target === benchmarkModal) benchmarkModal.classList.add('hidden');
});

// Inicialización
resetGame();
