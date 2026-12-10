class FamiliaJoestarRecompensa:
    def __init__(self):
        self.titulo = "O Grande Teatro Joestar"

    def renderizar_svg(self) -> str:
        return """
        <svg id="svg-palco-final" viewBox="0 0 920 420" class="familia-svg" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="coracaoGiganteGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#ff8fa3"/>
                    <stop offset="45%" stop-color="#ff2a85"/>
                    <stop offset="100%" stop-color="#a4161a"/>
                </linearGradient>

                <linearGradient id="ouroJojoFinal" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#fff3b0"/>
                    <stop offset="50%" stop-color="#f4c430"/>
                    <stop offset="100%" stop-color="#b8860b"/>
                </linearGradient>

                <linearGradient id="cortinaTeatro" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#800f2f"/>
                    <stop offset="50%" stop-color="#c9184a"/>
                    <stop offset="100%" stop-color="#590d22"/>
                </linearGradient>

                <radialGradient id="ondaZaWarudoGrad" cx="50%" cy="50%" r="50%">
                    <stop offset="0%" stop-color="#00e5ff" stop-opacity="0"/>
                    <stop offset="70%" stop-color="#9d4edd" stop-opacity="0.55"/>
                    <stop offset="92%" stop-color="#f4c430" stop-opacity="0.85"/>
                    <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
                </radialGradient>

                <radialGradient id="auraJojoGrad" cx="50%" cy="50%" r="50%">
                    <stop offset="0%" stop-color="#ff2a85" stop-opacity="0.55"/>
                    <stop offset="55%" stop-color="#9d4edd" stop-opacity="0.3"/>
                    <stop offset="100%" stop-color="#48bfe3" stop-opacity="0"/>
                </radialGradient>
            </defs>

            <!-- Palco -->
            <rect x="10" y="12" width="900" height="390" rx="10" fill="#fff5f6" stroke="#1b141a" stroke-width="4"/>

            <!-- Linhas de Velocidade / Impacto de Mangá -->
            <g id="linhas-acao-manga" class="linhas-acao-ocultas" stroke="#ff2a85" stroke-width="2.2" opacity="0.35">
                <line x1="365" y1="240" x2="20" y2="30"/>
                <line x1="365" y1="240" x2="180" y2="15"/>
                <line x1="365" y1="240" x2="365" y2="12"/>
                <line x1="365" y1="240" x2="560" y2="15"/>
                <line x1="365" y1="240" x2="730" y2="30"/>
                <line x1="365" y1="240" x2="15" y2="160"/>
                <line x1="365" y1="240" x2="730" y2="170"/>
            </g>

            <polygon points="10,335 910,335 910,402 10,402" fill="#d4a373" stroke="#1b141a" stroke-width="3.5"/>
            <line x1="10" y1="365" x2="910" y2="365" stroke="#bc8a5f" stroke-width="2"/>

            <!-- Canto do DIO -->
            <polygon points="735,12 910,12 910,335 705,335" fill="#1b141a" stroke="#1b141a" stroke-width="3"/>
            <text x="854" y="62" text-anchor="end" font-family="'Anton', sans-serif" font-size="14" letter-spacing="1.5" fill="#f4c430">
                CANTO DO DIO
            </text>

            <!-- Cortinas -->
            <path d="M 10 12 L 55 12 Q 48 180 10 335 Z" fill="url(#cortinaTeatro)" stroke="#1b141a" stroke-width="3"/>
            <path d="M 910 12 L 865 12 Q 872 180 910 335 Z" fill="url(#cortinaTeatro)" stroke="#1b141a" stroke-width="3"/>
            <path d="M 10 12 Q 235 55 460 18 Q 685 55 910 12 Z" fill="url(#cortinaTeatro)" stroke="#1b141a" stroke-width="3"/>

            <!-- Coração Gigante -->
            <g id="coracao-gigante-final" class="coracao-teatro-oculto" transform="translate(455, 118)">
                <g class="coracao-gigante-pulso">
                    <path d="M 0 65 C -90 -15, -90 -85, 0 -35 C 90 -85, 90 -15, 0 65 Z" 
                          fill="url(#coracaoGiganteGrad)" stroke="#1b141a" stroke-width="4.5"/>
                    <path d="M -38 -28 Q -22 -45 -8 -32" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>
                    <text x="0" y="-2" text-anchor="middle" font-family="'Anton', sans-serif" font-size="22" letter-spacing="2" fill="#ffffff" stroke="#1b141a" stroke-width="0.9">
                        ESTHER
                    </text>
                    <text x="0" y="16" text-anchor="middle" font-weight="800" font-size="9" fill="#fff3b0">
                        MEU CORAÇÃO
                    </text>
                </g>
            </g>

            <!-- 1. JONATHAN -->
            <g id="char-jonathan" class="ator-jojo grupo-esquerda" transform="translate(72, 265)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -22 18 L -34 -12 L -22 -15 L -14 14 Z" fill="#2b4c7e" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 22 18 L 34 -12 L 22 -15 L 14 14 Z" fill="#2b4c7e" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -24 14 L 24 14 L 28 68 L -28 68 Z" fill="#2b4c7e" stroke="#1b141a" stroke-width="2.8" stroke-linejoin="round"/>
                    <path d="M -14 14 L 0 38 L 14 14 Z" fill="#d90429" stroke="#1b141a" stroke-width="2"/>

                    <circle cx="-28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <circle cx="28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <path d="M -27 -22 C -29 4, -18 14, 0 14 C 18 14, 29 4, 27 -22 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.8"/>
                    <ellipse cx="-16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.7"/>
                    <ellipse cx="16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.7"/>

                    <g class="olhos-ator">
                        <ellipse cx="-10" cy="-6" rx="4.2" ry="5.8" fill="#1b141a"/>
                        <ellipse cx="-10" cy="-4.2" rx="3.4" ry="3.4" fill="#3a86ff"/>
                        <circle cx="-11.5" cy="-8.5" r="1.4" fill="#ffffff"/>
                        <ellipse cx="10" cy="-6" rx="4.2" ry="5.8" fill="#1b141a"/>
                        <ellipse cx="10" cy="-4.2" rx="3.4" ry="3.4" fill="#3a86ff"/>
                        <circle cx="8.5" cy="-8.5" r="1.4" fill="#ffffff"/>
                    </g>

                    <path d="M -16 -14 L -5 -12" stroke="#1b141a" stroke-width="2.4" stroke-linecap="round"/>
                    <path d="M 16 -14 L 5 -12" stroke="#1b141a" stroke-width="2.4" stroke-linecap="round"/>
                    <path d="M -5 5 Q 0 9 5 5" fill="none" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>

                    <path d="M -30 -14 C -36 -42, 36 -42, 30 -14 C 14 -20, -14 -20, -30 -14 Z" fill="#1d3557" stroke="#1b141a" stroke-width="2.8"/>
                    <text x="0" y="84" text-anchor="middle" font-weight="800" font-size="10.5" fill="#1b141a">Jonathan</text>
                </g>
            </g>

            <!-- 2. SPEEDWAGON -->
            <g id="char-speedwagon" class="ator-jojo grupo-esquerda" transform="translate(142, 267)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -21 18 L -32 -10 L -20 -13 L -12 14 Z" fill="#495057" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 21 18 L 32 -10 L 20 -13 L 12 14 Z" fill="#495057" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -23 14 L 23 14 L 26 66 L -26 66 Z" fill="#495057" stroke="#1b141a" stroke-width="2.6"/>
                    <path d="M -10 14 L 0 32 L 10 14 Z" fill="#ffffff" stroke="#1b141a" stroke-width="1.8"/>

                    <circle cx="-26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <circle cx="26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <path d="M -25 -20 C -27 4, -16 14, 0 14 C 16 14, 27 4, 25 -20 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.6"/>
                    <ellipse cx="-15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>
                    <ellipse cx="15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>

                    <g class="olhos-ator">
                        <ellipse cx="-9" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="-9" cy="-3.2" rx="3.2" ry="3.2" fill="#495057"/>
                        <circle cx="-10.5" cy="-7.5" r="1.3" fill="#ffffff"/>
                        <ellipse cx="9" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="9" cy="-3.2" rx="3.2" ry="3.2" fill="#495057"/>
                        <circle cx="7.5" cy="-7.5" r="1.3" fill="#ffffff"/>
                    </g>

                    <path d="M -14 -13 Q -9 -16 -4 -12" fill="none" stroke="#1b141a" stroke-width="2.2" stroke-linecap="round"/>
                    <path d="M 4 -12 Q 9 -16 14 -13" fill="none" stroke="#1b141a" stroke-width="2.2" stroke-linecap="round"/>
                    <path d="M -5 4 Q 0 10 5 4 Z" fill="#ffffff" stroke="#1b141a" stroke-width="1.8"/>

                    <path d="M -30 -12 C -34 -32, 34 -32, 30 -12 Z" fill="#f4d03f" stroke="#1b141a" stroke-width="2.5"/>
                    <rect x="-17" y="-46" width="34" height="20" fill="#ffffff" stroke="#1b141a" stroke-width="2.5"/>
                    <rect x="-24" y="-27" width="48" height="5" rx="2" fill="#ffffff" stroke="#1b141a" stroke-width="2.2"/>
                    <text x="0" y="82" text-anchor="middle" font-weight="800" font-size="10" fill="#1b141a">Speedwagon</text>
                </g>
            </g>

            <!-- 3. JOSEPH -->
            <g id="char-joseph" class="ator-jojo grupo-esquerda" transform="translate(215, 265)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -22 18 L -34 -12 L -22 -15 L -14 14 Z" fill="#4a7c59" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 22 18 L 34 -12 L 22 -15 L 14 14 Z" fill="#4a7c59" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -24 14 L 24 14 L 28 68 L -28 68 Z" fill="#4a7c59" stroke="#1b141a" stroke-width="2.8"/>
                    <path d="M -25 14 L 25 14 L 21 26 L -21 26 Z" fill="#f4c430" stroke="#1b141a" stroke-width="2"/>

                    <circle cx="-28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <circle cx="28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <path d="M -27 -22 C -29 4, -18 14, 0 14 C 18 14, 29 4, 27 -22 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.8"/>
                    <ellipse cx="-16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.7"/>
                    <ellipse cx="16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.7"/>

                    <g class="olhos-ator">
                        <ellipse cx="-10" cy="-6" rx="4.2" ry="5.8" fill="#1b141a"/>
                        <ellipse cx="-10" cy="-4.2" rx="3.4" ry="3.4" fill="#2d6a4f"/>
                        <circle cx="-11.5" cy="-8.5" r="1.4" fill="#ffffff"/>
                        <ellipse cx="10" cy="-6" rx="4.2" ry="5.8" fill="#1b141a"/>
                        <ellipse cx="10" cy="-4.2" rx="3.4" ry="3.4" fill="#2d6a4f"/>
                        <circle cx="8.5" cy="-8.5" r="1.4" fill="#ffffff"/>
                    </g>

                    <path d="M -16 -14 L -5 -11" stroke="#1b141a" stroke-width="2.5" stroke-linecap="round"/>
                    <path d="M 16 -15 L 5 -11" stroke="#1b141a" stroke-width="2.5" stroke-linecap="round"/>
                    <path d="M -6 5 Q 2 10 8 2" fill="none" stroke="#1b141a" stroke-width="2.4" stroke-linecap="round"/>

                    <path d="M -32 -14 L -37 -34 L -16 -26 L -5 -42 L 6 -28 L 18 -38 L 32 -20 L 30 -12 C 14 -20, -14 -20, -32 -14 Z" 
                          fill="#5c3a21" stroke="#1b141a" stroke-width="2.8" stroke-linejoin="round"/>
                    <rect x="-15" y="-26" width="12" height="7" rx="2" fill="#00e5ff" stroke="#1b141a" stroke-width="1.8"/>
                    <rect x="3" y="-26" width="12" height="7" rx="2" fill="#00e5ff" stroke="#1b141a" stroke-width="1.8"/>
                    <text x="0" y="84" text-anchor="middle" font-weight="800" font-size="10.5" fill="#1b141a">Joseph</text>
                </g>
            </g>

            <!-- 4. CAESAR -->
            <g id="char-caesar" class="ator-jojo grupo-esquerda" transform="translate(285, 267)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -21 18 L -32 -10 L -20 -13 L -12 14 Z" fill="#f4a261" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 21 18 L 32 -10 L 20 -13 L 12 14 Z" fill="#f4a261" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -23 14 L 23 14 L 26 66 L -26 66 Z" fill="#f4a261" stroke="#1b141a" stroke-width="2.6"/>

                    <circle cx="-26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <circle cx="26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <path d="M -25 -20 C -27 4, -16 14, 0 14 C 16 14, 27 4, 25 -20 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.6"/>
                    <ellipse cx="-15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>
                    <ellipse cx="15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>

                    <g class="olhos-ator">
                        <ellipse cx="-9" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="-9" cy="-3.2" rx="3.2" ry="3.2" fill="#48cae4"/>
                        <circle cx="-10.5" cy="-7.5" r="1.3" fill="#ffffff"/>
                        <ellipse cx="9" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="9" cy="-3.2" rx="3.2" ry="3.2" fill="#48cae4"/>
                        <circle cx="7.5" cy="-7.5" r="1.3" fill="#ffffff"/>
                    </g>

                    <path d="M -14 -13 L -4 -11" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>
                    <path d="M 14 -13 L 4 -11" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>
                    <path d="M -5 5 Q 0 9 5 5" fill="none" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>

                    <path d="M -30 -12 C -34 -38, 34 -38, 30 -12 Z" fill="#ffd166" stroke="#1b141a" stroke-width="2.6"/>
                    <rect x="-26" y="-23" width="52" height="5" fill="#e63946" stroke="#1b141a" stroke-width="1.5"/>
                    <text x="0" y="82" text-anchor="middle" font-weight="800" font-size="10.5" fill="#1b141a">Caesar</text>
                </g>
            </g>

            <!-- 5. VOCÊ NO CENTRO (COM JOJO POSES) -->
            <g id="char-voce" class="ator-jojo" transform="translate(365, 262)">
                <circle id="aura-jojo-voce" cx="0" cy="10" r="68" fill="url(#auraJojoGrad)" class="aura-oculta"/>

                <g id="voce-pose-wrapper" class="pose-container anim-ator-vivo">
                    <g id="voce-braco-esq" class="braco-articulado" style="transform-origin: -20px 18px;">
                        <path d="M -23 18 L -36 -14 L -23 -17 L -14 14 Z" fill="#bde0fe" stroke="#1b141a" stroke-width="2.8"/>
                        <circle cx="-29" cy="-18" r="6" fill="#e0a97d" stroke="#1b141a" stroke-width="2.2"/>
                    </g>

                    <g id="voce-braco-dir" class="braco-articulado" style="transform-origin: 20px 18px;">
                        <path d="M 23 18 L 36 -14 L 23 -17 L 14 14 Z" fill="#bde0fe" stroke="#1b141a" stroke-width="2.8"/>
                        <circle cx="29" cy="-18" r="6" fill="#e0a97d" stroke="#1b141a" stroke-width="2.2"/>
                    </g>

                    <path d="M -25 14 L 25 14 L 29 70 L -29 70 Z" fill="#bde0fe" stroke="#1b141a" stroke-width="3" stroke-linejoin="round"/>
                    <path d="M -12 14 L 0 28 L 12 14" fill="none" stroke="#1b141a" stroke-width="2.4"/>
                    <line x1="0" y1="28" x2="0" y2="70" stroke="#1b141a" stroke-width="2"/>
                    <circle cx="0" cy="40" r="2" fill="#1b141a"/>
                    <circle cx="0" cy="54" r="2" fill="#1b141a"/>

                    <g id="voce-cabeca" style="transform-origin: 0px 12px; transition: transform 0.35s ease;">
                        <circle cx="-29" cy="-4" r="7" fill="#e0a97d" stroke="#1b141a" stroke-width="2.5"/>
                        <circle cx="29" cy="-4" r="7" fill="#e0a97d" stroke="#1b141a" stroke-width="2.5"/>
                        <path d="M -28 -22 C -30 6, -18 16, 0 16 C 18 16, 30 6, 28 -22 Z" fill="#e0a97d" stroke="#1b141a" stroke-width="3"/>
                        <ellipse cx="-17" cy="4" rx="6.8" ry="4.2" fill="#ff8fa3" opacity="0.65"/>
                        <ellipse cx="17" cy="4" rx="6.8" ry="4.2" fill="#ff8fa3" opacity="0.65"/>

                        <path d="M -30 -16 C -30 -38, 30 -38, 30 -16 C 16 -22, -16 -22, -30 -16 Z" fill="#1b141a" stroke="#1b141a" stroke-width="2.8"/>

                        <rect x="-21" y="-12" width="17" height="12" rx="2.5" fill="rgba(255,255,255,0.22)" stroke="#1b141a" stroke-width="2.6"/>
                        <rect x="4" y="-12" width="17" height="12" rx="2.5" fill="rgba(255,255,255,0.22)" stroke="#1b141a" stroke-width="2.6"/>
                        <line x1="-4" y1="-7" x2="4" y2="-7" stroke="#1b141a" stroke-width="2.6"/>

                        <ellipse cx="-12" cy="-6" rx="3.8" ry="5.2" fill="#1b141a"/>
                        <circle cx="-13.2" cy="-8" r="1.4" fill="#ffffff"/>
                        <ellipse cx="12" cy="-6" rx="3.8" ry="5.2" fill="#1b141a"/>
                        <circle cx="10.8" cy="-8" r="1.4" fill="#ffffff"/>
                        <path d="M -6 6 Q 0 11 6 6" fill="none" stroke="#1b141a" stroke-width="2.5" stroke-linecap="round"/>
                    </g>

                    <g id="voce-menacing-lado" class="aura-oculta" font-weight="900" fill="#1b141a">
                        <text x="-48" y="-22" font-size="16">ゴ</text>
                        <text x="-54" y="4" font-size="14">ゴ</text>
                        <text x="38" y="-26" font-size="16">ゴ</text>
                        <text x="44" y="2" font-size="14">ゴ</text>
                    </g>

                    <rect x="-24" y="74" width="48" height="16" rx="4" fill="#f4c430" stroke="#1b141a" stroke-width="1.8"/>
                    <text x="0" y="85" text-anchor="middle" font-weight="900" font-size="10" fill="#1b141a">VOCÊ</text>
                </g>
            </g>

            <!-- 6. JOTARO -->
            <g id="char-jotaro" class="ator-jojo grupo-direita" transform="translate(445, 265)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -22 18 L -34 -12 L -22 -15 L -14 14 Z" fill="#1b1e3d" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 22 18 L 34 -12 L 22 -15 L 14 14 Z" fill="#1b1e3d" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -24 14 L 24 14 L 28 68 L -28 68 Z" fill="#1b1e3d" stroke="#1b141a" stroke-width="2.8"/>
                    <path d="M -12 16 Q 0 30 12 16" fill="none" stroke="#f4c430" stroke-width="3" stroke-linecap="round"/>

                    <circle cx="-28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <circle cx="28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <path d="M -27 -22 C -29 4, -18 14, 0 14 C 18 14, 29 4, 27 -22 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.8"/>
                    <ellipse cx="-16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.6"/>
                    <ellipse cx="16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.6"/>

                    <g class="olhos-ator">
                        <ellipse cx="-10" cy="-5" rx="4.2" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="-10" cy="-3.5" rx="3.2" ry="3.2" fill="#48cae4"/>
                        <circle cx="-11.5" cy="-7.5" r="1.4" fill="#ffffff"/>
                        <ellipse cx="10" cy="-5" rx="4.2" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="10" cy="-3.5" rx="3.2" ry="3.2" fill="#48cae4"/>
                        <circle cx="8.5" cy="-7.5" r="1.4" fill="#ffffff"/>
                    </g>

                    <path d="M -16 -12 L -5 -9" stroke="#1b141a" stroke-width="2.8" stroke-linecap="round"/>
                    <path d="M 16 -12 L 5 -9" stroke="#1b141a" stroke-width="2.8" stroke-linecap="round"/>
                    <path d="M -5 6 Q 0 8 5 5" fill="none" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>

                    <path d="M -30 -16 L 30 -16 L 26 -36 L -26 -36 Z" fill="#1b1e3d" stroke="#1b141a" stroke-width="2.8"/>
                    <path d="M -34 -16 L 18 -16 L 12 -10 L -34 -12 Z" fill="#0f1124" stroke="#1b141a" stroke-width="2.4"/>
                    <circle cx="5" cy="-26" r="3.8" fill="#f4c430"/>
                    <text x="0" y="84" text-anchor="middle" font-weight="800" font-size="10.5" fill="#1b141a">Jotaro</text>
                </g>
            </g>

            <!-- 7. KAKYOIN -->
            <g id="char-kakyoin" class="ator-jojo grupo-direita" transform="translate(515, 267)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -21 18 L -32 -10 L -20 -13 L -12 14 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 21 18 L 32 -10 L 20 -13 L 12 14 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -23 14 L 23 14 L 26 66 L -26 66 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="2.6"/>

                    <circle cx="-26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <circle cx="26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <circle cx="-26" cy="5" r="3.2" fill="#d90429" stroke="#1b141a" stroke-width="1.2"/>
                    <circle cx="26" cy="5" r="3.2" fill="#d90429" stroke="#1b141a" stroke-width="1.2"/>

                    <path d="M -25 -20 C -27 4, -16 14, 0 14 C 16 14, 27 4, 25 -20 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.6"/>
                    <ellipse cx="-15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>
                    <ellipse cx="15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>

                    <g class="olhos-ator">
                        <ellipse cx="-8" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="-8" cy="-3.2" rx="3.2" ry="3.2" fill="#9d4edd"/>
                        <circle cx="-9.5" cy="-7.5" r="1.3" fill="#ffffff"/>
                        <ellipse cx="9" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="9" cy="-3.2" rx="3.2" ry="3.2" fill="#9d4edd"/>
                        <circle cx="7.5" cy="-7.5" r="1.3" fill="#ffffff"/>
                    </g>

                    <path d="M -5 5 Q 0 9 5 5" fill="none" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>

                    <path d="M -30 -12 C -34 -38, 34 -38, 30 -12 C 12 -20, -12 -20, -30 -12 Z" fill="#c9184a" stroke="#1b141a" stroke-width="2.6"/>
                    <path d="M -16 -20 Q -24 -2 -13 10" fill="none" stroke="#c9184a" stroke-width="5" stroke-linecap="round"/>
                    <text x="0" y="82" text-anchor="middle" font-weight="800" font-size="10.5" fill="#1b141a">Kakyoin</text>
                </g>
            </g>

            <!-- 8. JOSUKE -->
            <g id="char-josuke-final" class="ator-jojo grupo-direita" transform="translate(588, 265)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -22 18 L -34 -12 L -22 -15 L -14 14 Z" fill="#22264c" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 22 18 L 34 -12 L 22 -15 L 14 14 Z" fill="#22264c" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -24 14 L 24 14 L 28 68 L -28 68 Z" fill="#22264c" stroke="#1b141a" stroke-width="2.8"/>
                    <path d="M -12 14 L 0 40 L 12 14 Z" fill="#f4c430"/>
                    <path d="M 10 31 C 5 26, 5 22, 10 25 C 15 22, 15 26, 10 31 Z" fill="#f4c430" stroke="#1b141a" stroke-width="1.3"/>

                    <circle cx="-28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <circle cx="28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.4"/>
                    <path d="M -27 -22 C -29 4, -18 14, 0 14 C 18 14, 29 4, 27 -22 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.8"/>
                    <ellipse cx="-16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.7"/>
                    <ellipse cx="16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.7"/>

                    <g class="olhos-ator">
                        <ellipse cx="-10" cy="-6" rx="4.2" ry="5.8" fill="#1b141a"/>
                        <ellipse cx="-10" cy="-4.2" rx="3.4" ry="3.4" fill="#40916c"/>
                        <circle cx="-11.5" cy="-8.5" r="1.4" fill="#ffffff"/>
                        <ellipse cx="10" cy="-6" rx="4.2" ry="5.8" fill="#1b141a"/>
                        <ellipse cx="10" cy="-4.2" rx="3.4" ry="3.4" fill="#40916c"/>
                        <circle cx="8.5" cy="-8.5" r="1.4" fill="#ffffff"/>
                    </g>

                    <path d="M -16 -14 L -5 -11" stroke="#1b141a" stroke-width="2.5" stroke-linecap="round"/>
                    <path d="M 16 -14 L 5 -11" stroke="#1b141a" stroke-width="2.5" stroke-linecap="round"/>
                    <path d="M -5 5 Q 0 9 5 5" fill="none" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>

                    <path d="M -32 -14 C -40 -42, 40 -42, 32 -14 C 14 -20, -14 -20, -32 -14 Z" fill="#141836" stroke="#1b141a" stroke-width="2.8"/>
                    <path d="M -14 -34 L -14 -18 M 0 -36 L 0 -19 M 14 -34 L 14 -18" stroke="#4c569e" stroke-width="1.8"/>
                    <text x="0" y="84" text-anchor="middle" font-weight="800" font-size="10.5" fill="#1b141a">Josuke</text>
                </g>
            </g>

            <!-- 9. OKUYASU -->
            <g id="char-okuyasu" class="ator-jojo grupo-direita" transform="translate(658, 267)">
                <g class="pose-container anim-ator-vivo">
                    <path d="M -21 18 L -32 -10 L -20 -13 L -12 14 Z" fill="#1d4ed8" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="-26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 21 18 L 32 -10 L 20 -13 L 12 14 Z" fill="#1d4ed8" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="26" cy="-14" r="5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -23 14 L 23 14 L 26 66 L -26 66 Z" fill="#1d4ed8" stroke="#1b141a" stroke-width="2.6"/>
                    <circle cx="11" cy="28" r="5" fill="#f4c430" stroke="#1b141a" stroke-width="1.5"/>

                    <circle cx="-26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <circle cx="26" cy="-4" r="6" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.3"/>
                    <path d="M -25 -20 C -27 4, -16 14, 0 14 C 16 14, 27 4, 25 -20 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.6"/>
                    <ellipse cx="-15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>
                    <ellipse cx="15" cy="3" rx="6" ry="3.8" fill="#ff8fa3" opacity="0.7"/>

                    <g class="olhos-ator">
                        <ellipse cx="-9" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <circle cx="-10.5" cy="-7.5" r="1.4" fill="#ffffff"/>
                        <ellipse cx="9" cy="-5" rx="4" ry="5.5" fill="#1b141a"/>
                        <circle cx="7.5" cy="-7.5" r="1.4" fill="#ffffff"/>
                    </g>

                    <path d="M -14 -13 Q -9 -16 -4 -12" fill="none" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>
                    <path d="M 4 -12 Q 9 -16 14 -13" fill="none" stroke="#1b141a" stroke-width="2.3" stroke-linecap="round"/>
                    <path d="M -7 4 Q 0 11 7 4 Z" fill="#ffffff" stroke="#1b141a" stroke-width="1.8"/>

                    <path d="M -22 -16 L -18 -36 L 18 -36 L 22 -16 C 10 -22, -10 -22, -22 -16 Z" fill="#1b141a" stroke="#1b141a" stroke-width="2.6"/>
                    <path d="M -17 -12 L -19 4 M 17 -12 L 19 4" stroke="#1b141a" stroke-width="2.2" stroke-linecap="round"/>
                    <text x="0" y="82" text-anchor="middle" font-weight="800" font-size="10.5" fill="#1b141a">Okuyasu</text>
                </g>
            </g>

            <!-- 10. DIO NO CANTO DIREITO -->
            <g id="char-dio" class="ator-jojo" transform="translate(805, 265)">
                <g id="dio-corpo-nocaute" class="pose-container anim-ator-vivo">
                    <path d="M -22 18 L -34 -12 L -22 -15 L -14 14 Z" fill="url(#ouroJojoFinal)" stroke="#ffffff" stroke-width="2"/>
                    <circle cx="-28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 22 18 L 34 -12 L 22 -15 L 14 14 Z" fill="url(#ouroJojoFinal)" stroke="#ffffff" stroke-width="2"/>
                    <circle cx="28" cy="-16" r="5.5" fill="#ffe5d9" stroke="#1b141a" stroke-width="2"/>

                    <path d="M -24 14 L 24 14 L 28 68 L -28 68 Z" fill="url(#ouroJojoFinal)" stroke="#ffffff" stroke-width="2.2"/>
                    <path d="M -12 14 L 0 38 L 12 14 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="1.8"/>

                    <circle cx="-28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#ffffff" stroke-width="2"/>
                    <circle cx="28" cy="-4" r="6.5" fill="#ffe5d9" stroke="#ffffff" stroke-width="2"/>
                    <path d="M -27 -22 C -29 4, -18 14, 0 14 C 18 14, 29 4, 27 -22 Z" fill="#ffe5d9" stroke="#ffffff" stroke-width="2.2"/>
                    <ellipse cx="-16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.65"/>
                    <ellipse cx="16" cy="3" rx="6.5" ry="4" fill="#ff8fa3" opacity="0.65"/>

                    <g id="dio-olhos-normais">
                        <ellipse cx="-10" cy="-5" rx="4.2" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="-10" cy="-3.5" rx="3.2" ry="3.2" fill="#d90429"/>
                        <circle cx="-11.5" cy="-7.5" r="1.4" fill="#fff3b0"/>
                        <ellipse cx="10" cy="-5" rx="4.2" ry="5.5" fill="#1b141a"/>
                        <ellipse cx="10" cy="-3.5" rx="3.2" ry="3.2" fill="#d90429"/>
                        <circle cx="8.5" cy="-7.5" r="1.4" fill="#fff3b0"/>
                    </g>

                    <g id="dio-olhos-ko" style="display: none;">
                        <path d="M -14 -9 L -6 -1 M -6 -9 L -14 -1" stroke="#1b141a" stroke-width="2.5" stroke-linecap="round"/>
                        <path d="M 6 -9 L 14 -1 M 14 -9 L 6 -1" stroke="#1b141a" stroke-width="2.5" stroke-linecap="round"/>
                    </g>

                    <path d="M -16 -13 L -5 -9" stroke="#1b141a" stroke-width="2.6" stroke-linecap="round"/>
                    <path d="M 16 -13 L 5 -9" stroke="#1b141a" stroke-width="2.6" stroke-linecap="round"/>
                    <path d="M -7 4 Q 0 12 7 3 Z" fill="#ffffff" stroke="#1b141a" stroke-width="1.8"/>

                    <path d="M -32 -12 L -39 -34 L -16 -26 L -5 -42 L 5 -28 L 16 -40 L 28 -24 L 37 -32 L 32 -12 C 14 -20, -14 -20, -32 -12 Z" 
                          fill="#f4c430" stroke="#1b141a" stroke-width="2.5" stroke-linejoin="round"/>
                    <rect x="-26" y="-21" width="52" height="4.5" fill="#2d6a4f"/>
                    <path d="M 0 -14 C -5 -19, -5 -24, 0 -21 C 5 -24, 5 -19, 0 -14 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="1"/>
                    <text x="0" y="84" text-anchor="middle" font-weight="900" font-size="11.5" fill="#f4c430">DIO</text>

                    <g id="dio-estrelas-ko" style="display: none;" transform="translate(0, -52)">
                        <text x="-18" y="0" font-size="14" fill="#f4c430">★</text>
                        <text x="0" y="-8" font-size="16" fill="#fff3b0">★</text>
                        <text x="16" y="2" font-size="14" fill="#f4c430">★</text>
                    </g>
                </g>
            </g>

            <circle id="onda-za-warudo" cx="805" cy="240" r="10" fill="url(#ondaZaWarudoGrad)" class="onda-oculta" pointer-events="none"/>
        </svg>
        """