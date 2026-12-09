class JosukeHigashikata:
    def __init__(self):
        self.nome = "Josuke Higashikata"
        self.stand = "Crazy Diamond"
        self.parte = "Parte 4 | Especial de Fim de Ano"
        self.frase_efeito = "Gureto daze... Trouxe uma surpresa de fim de ano para você, Esther."

    def renderizar_svg(self) -> str:
        return """
        <svg id="svg-josuke" viewBox="0 0 420 355" class="personagem-svg" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="topeteChibiGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#141836"/>
                    <stop offset="50%" stop-color="#252b5c"/>
                    <stop offset="100%" stop-color="#0f1229"/>
                </linearGradient>

                <linearGradient id="casacoChibiGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                    <stop offset="0%" stop-color="#22264c"/>
                    <stop offset="100%" stop-color="#131630"/>
                </linearGradient>

                <linearGradient id="ouroChibi" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#fff3b0"/>
                    <stop offset="50%" stop-color="#f4c430"/>
                    <stop offset="100%" stop-color="#d49b1a"/>
                </linearGradient>

                <linearGradient id="cdRosaGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#ff758f"/>
                    <stop offset="55%" stop-color="#ff2a6d"/>
                    <stop offset="100%" stop-color="#c9184a"/>
                </linearGradient>

                <linearGradient id="cdAzulGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#caf0f8"/>
                    <stop offset="50%" stop-color="#72efdd"/>
                    <stop offset="100%" stop-color="#48bfe3"/>
                </linearGradient>
            </defs>

            <!-- Azevinho Natalino -->
            <g transform="translate(52, 58) rotate(-18)">
                <path d="M 0 0 C -12 -10, -24 -4, -22 6 C -14 6, -8 10, 0 0 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="2"/>
                <path d="M 0 0 C 12 -10, 24 -4, 22 6 C 14 6, 8 10, 0 0 Z" fill="#40916c" stroke="#1b141a" stroke-width="2"/>
                <circle cx="-3" cy="2" r="4.5" fill="#d90429" stroke="#1b141a" stroke-width="1.5"/>
                <circle cx="4" cy="3" r="4.5" fill="#ef233c" stroke="#1b141a" stroke-width="1.5"/>
                <circle cx="0" cy="-2" r="4.5" fill="#d90429" stroke="#1b141a" stroke-width="1.5"/>
            </g>

            <!-- CORPO DO JOSUKE CHIBI -->
            <g id="josuke-chibi-corpo" class="anim-chibi-bounce" transform="translate(46, 6)">
                <path d="M 118 195 L 242 195 L 254 275 L 106 275 Z" fill="url(#casacoChibiGrad)" stroke="#1b141a" stroke-width="3.5" stroke-linejoin="round"/>
                <path d="M 142 195 L 180 265 L 218 195 Z" fill="#f4c430" stroke="#1b141a" stroke-width="2.5"/>

                <path d="M 134 190 L 114 206 L 146 258 L 154 240 Z" fill="#ffffff" stroke="#1b141a" stroke-width="3" stroke-linejoin="round"/>
                <g transform="translate(132, 232)">
                    <circle cx="0" cy="0" r="14" fill="url(#ouroChibi)" stroke="#1b141a" stroke-width="2.5"/>
                    <line x1="0" y1="-13" x2="0" y2="13" stroke="#1b141a" stroke-width="2.5"/>
                    <line x1="0" y1="0" x2="-9" y2="9" stroke="#1b141a" stroke-width="2.5"/>
                    <line x1="0" y1="0" x2="9" y2="9" stroke="#1b141a" stroke-width="2.5"/>
                </g>

                <path d="M 205 202 Q 245 205 256 235 L 222 248 Q 205 225 195 215 Z" fill="#d90429" stroke="#1b141a" stroke-width="2.5"/>
                <path d="M 215 208 L 245 222 M 210 218 L 238 232" stroke="#2d6a4f" stroke-width="3"/>
                <path d="M 225 206 L 215 235 M 238 212 L 228 242" stroke="#f4c430" stroke-width="1.5"/>

                <path d="M 196 192 L 234 192 L 230 232 L 194 226 Z" fill="url(#casacoChibiGrad)" stroke="#1b141a" stroke-width="3" stroke-linejoin="round"/>
                <g transform="translate(214, 210) scale(0.75)">
                    <circle cx="0" cy="-8" r="3" fill="none" stroke="#f4c430" stroke-width="2.2"/>
                    <line x1="0" y1="-5" x2="0" y2="9" stroke="#f4c430" stroke-width="2.2"/>
                    <line x1="-5" y1="-1" x2="5" y2="-1" stroke="#f4c430" stroke-width="2.2"/>
                    <path d="M -8 4 Q 0 12 8 4" fill="none" stroke="#f4c430" stroke-width="2.2" stroke-linecap="round"/>
                </g>

                <path d="M 196 244 C 180 230, 180 216, 196 225 C 212 216, 212 230, 196 244 Z" 
                      fill="url(#ouroChibi)" stroke="#1b141a" stroke-width="2.5"/>

                <g id="grupo-presente" class="anim-presente">
                    <path d="M 114 232 L 84 252 L 94 272 L 126 258 Z" fill="url(#casacoChibiGrad)" stroke="#1b141a" stroke-width="3"/>
                    <rect x="80" y="248" width="12" height="24" rx="5" fill="#ffffff" stroke="#1b141a" stroke-width="2.5"/>
                    <ellipse cx="76" cy="264" rx="13" ry="9" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.5"/>
                    
                    <g transform="translate(56, 214)">
                        <rect x="0" y="10" width="42" height="36" rx="4" fill="#fff1e6" stroke="#1b141a" stroke-width="2.5"/>
                        <rect x="-3" y="4" width="48" height="10" rx="3" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.5"/>
                        <rect x="17" y="4" width="8" height="42" fill="#e63946" stroke="#1b141a" stroke-width="1.5"/>
                        <rect x="-3" y="22" width="48" height="7" fill="#e63946" stroke="#1b141a" stroke-width="1.5"/>
                        <path d="M 21 5 C 8 -8, 2 4, 21 6 C 40 4, 34 -8, 21 5 Z" fill="#e63946" stroke="#1b141a" stroke-width="2"/>
                    </g>
                </g>

                <g>
                    <path d="M 232 232 L 260 255 L 242 275 L 214 256 Z" fill="url(#casacoChibiGrad)" stroke="#1b141a" stroke-width="3"/>
                    <rect x="236" y="246" width="22" height="10" rx="4" transform="rotate(35 236 246)" fill="#ffffff" stroke="#1b141a" stroke-width="2.2"/>
                    <path d="M 204 266 C 204 254, 228 254, 228 268 L 228 276 L 204 276 Z" fill="#ffe5d9" stroke="#1b141a" stroke-width="2.5"/>
                    <line x1="212" y1="264" x2="212" y2="275" stroke="#1b141a" stroke-width="2"/>
                    <line x1="220" y1="264" x2="220" y2="275" stroke="#1b141a" stroke-width="2"/>
                </g>
            </g>

            <!-- CABEÇA DO JOSUKE CHIBI -->
            <g id="josuke-chibi-cabeca" class="anim-cabeca-chibi" transform="translate(46, 6)">
                <circle cx="244" cy="176" r="16" fill="#ffe5d9" stroke="#1b141a" stroke-width="3"/>
                <path d="M 240 174 Q 246 172 248 178" fill="none" stroke="#1b141a" stroke-width="2" stroke-linecap="round"/>
                <circle cx="236" cy="187" r="3.5" fill="#495057" stroke="#1b141a" stroke-width="1.5"/>
                <circle cx="122" cy="172" r="13" fill="#ffe5d9" stroke="#1b141a" stroke-width="3"/>

                <path d="M 122 142 C 118 188, 134 204, 180 204 C 224 204, 238 188, 234 142 Z" 
                      fill="#ffe5d9" stroke="#1b141a" stroke-width="3.5" stroke-linejoin="round"/>

                <ellipse cx="144" cy="184" rx="14" ry="9" fill="#ff8fa3" opacity="0.7"/>
                <ellipse cx="212" cy="184" rx="14" ry="9" fill="#ff8fa3" opacity="0.7"/>

                <ellipse cx="156" cy="164" rx="6.5" ry="9" fill="#1b141a"/>
                <ellipse cx="156" cy="167" rx="5.5" ry="5.5" fill="#40916c"/>
                <circle cx="154" cy="160" r="2" fill="#ffffff"/>

                <ellipse cx="198" cy="164" rx="6.5" ry="9" fill="#1b141a"/>
                <ellipse cx="198" cy="167" rx="5.5" ry="5.5" fill="#40916c"/>
                <circle cx="196" cy="160" r="2" fill="#ffffff"/>

                <path d="M 146 151 L 164 154" stroke="#1b141a" stroke-width="3.5" stroke-linecap="round"/>
                <path d="M 208 150 L 190 154" stroke="#1b141a" stroke-width="3.5" stroke-linecap="round"/>
                <path d="M 172 183 Q 180 187 187 181" fill="none" stroke="#1b141a" stroke-width="2.8" stroke-linecap="round"/>

                <path d="M 118 156 C 85 142, 82 95, 112 86 C 145 72, 215 68, 244 92 C 262 108, 254 144, 232 158 C 218 142, 145 146, 118 156 Z" 
                      fill="url(#topeteChibiGrad)" stroke="#1b141a" stroke-width="3.8" stroke-linejoin="round"/>
                <path d="M 248 146 L 264 152 L 250 156 Z" fill="#141836" stroke="#1b141a" stroke-width="2.5"/>

                <g stroke="#4c569e" stroke-width="2.2" fill="none" stroke-linecap="round">
                    <path d="M 114 96 Q 110 124 122 150"/>
                    <path d="M 128 91 Q 124 122 134 148"/>
                    <path d="M 142 87 Q 138 120 148 146"/>
                    <path d="M 156 84 Q 152 118 162 145"/>
                    <path d="M 170 82 Q 166 116 176 144"/>
                    <path d="M 184 82 Q 180 116 190 144"/>
                    <path d="M 198 84 Q 194 118 204 145"/>
                    <path d="M 212 87 Q 208 120 216 147"/>
                    <path d="M 226 92 Q 222 122 228 150"/>
                    <path d="M 124 94 Q 165 82 224 96" stroke="#6c78c9" stroke-width="2"/>
                </g>

                <g id="gorro-natal-josuke" class="gorro-visivel">
                    <path d="M 176 76 C 195 36, 265 34, 282 88 L 266 94 C 254 68, 224 68, 212 80 Z" 
                          fill="#d90429" stroke="#1b141a" stroke-width="3" stroke-linejoin="round"/>
                    <path d="M 164 78 C 162 66, 246 66, 248 84 C 250 94, 166 92, 164 78 Z" 
                          fill="#ffffff" stroke="#1b141a" stroke-width="3"/>
                    <circle cx="282" cy="96" r="11" fill="#ffffff" stroke="#1b141a" stroke-width="2.8"/>
                </g>
            </g>

            <!-- Guirlanda Base -->
            <g id="guirlanda-base" transform="translate(46, 6)">
                <path d="M 38 278 Q 180 264 322 278 Q 315 292 180 288 Q 45 292 38 278 Z" fill="#ffffff" stroke="#cfd8dc" stroke-width="2"/>
                <path d="M 65 276 Q 180 315 295 276" fill="none" stroke="#2d6a4f" stroke-width="14" stroke-linecap="round"/>
                <path d="M 65 276 Q 180 315 295 276" fill="none" stroke="#40916c" stroke-width="7" stroke-dasharray="10 8" stroke-linecap="round"/>

                <circle cx="95" cy="296" r="6" fill="#e63946" stroke="#1b141a" stroke-width="1.8"/>
                <ellipse cx="128" cy="304" rx="4.5" ry="7.5" fill="#f4c430" stroke="#1b141a" stroke-width="1.8"/>
                <circle cx="160" cy="305" r="5.5" fill="#e63946" stroke="#1b141a" stroke-width="1.8"/>
                <circle cx="235" cy="302" r="6" fill="#f4c430" stroke="#1b141a" stroke-width="1.8"/>
                <circle cx="268" cy="292" r="5.5" fill="#e63946" stroke="#1b141a" stroke-width="1.8"/>

                <g transform="translate(62, 276)">
                    <path d="M 0 0 L -22 -12 L -16 4 L -26 14 L -4 8 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="2"/>
                    <circle cx="-2" cy="0" r="4.5" fill="#d90429" stroke="#1b141a" stroke-width="1.5"/>
                    <circle cx="4" cy="4" r="4.5" fill="#ef233c" stroke="#1b141a" stroke-width="1.5"/>
                </g>
                <g transform="translate(298, 276)">
                    <path d="M 0 0 L 22 -12 L 16 4 L 26 14 L 4 8 Z" fill="#2d6a4f" stroke="#1b141a" stroke-width="2"/>
                    <circle cx="2" cy="0" r="4.5" fill="#d90429" stroke="#1b141a" stroke-width="1.5"/>
                    <circle cx="-4" cy="4" r="4.5" fill="#ef233c" stroke="#1b141a" stroke-width="1.5"/>
                </g>

                <g transform="translate(198, 294)">
                    <path d="M 0 0 C -14 -10, -18 6, 0 2 C 18 6, 14 -10, 0 0 Z" fill="#e63946" stroke="#1b141a" stroke-width="2"/>
                    <path d="M -2 2 L -10 16 M 2 2 L 10 16" stroke="#e63946" stroke-width="3" stroke-linecap="round"/>
                </g>
            </g>

            <!-- ============================================================
                 CRAZY DIAMOND NA FRENTE DO JOSUKE (COMO NO ANIME!)
                 ============================================================ -->
            <g id="crazy-diamond-stand" class="stand-invocacao" transform="translate(310, 155)">
                <g class="anim-stand-flutuar">
                    <!-- Tubos metálicos no ombro -->
                    <path d="M -18 32 Q -34 24 -38 40" fill="none" stroke="#adb5bd" stroke-width="5" stroke-linecap="round"/>
                    <path d="M -18 32 Q -34 24 -38 40" fill="none" stroke="#1b141a" stroke-width="1.8" stroke-dasharray="3 3"/>

                    <!-- Torso Rosa + Armadura Azul-Ciano -->
                    <path d="M -28 34 L 28 34 L 22 118 L -22 118 Z" fill="url(#cdRosaGrad)" stroke="#1b141a" stroke-width="3" stroke-linejoin="round"/>
                    <path d="M -24 38 L 0 58 L 24 38 L 20 70 L 0 82 L -20 70 Z" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2.5"/>
                    <rect x="-23" y="96" width="46" height="8" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2"/>
                    <path d="M 0 107 C -7 100, -7 93, 0 97 C 7 93, 7 100, 0 107 Z" fill="#e9ecef" stroke="#1b141a" stroke-width="1.8"/>

                    <!-- Braço Frontal em Guarda / Apontando para frente -->
                    <ellipse cx="-32" cy="40" rx="13" ry="10" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2.8"/>
                    <path d="M -40 46 L -64 64 L -42 82 L -22 60 Z" fill="url(#cdRosaGrad)" stroke="#1b141a" stroke-width="2.8"/>
                    <rect x="-56" y="66" width="16" height="8" rx="3" transform="rotate(-35 -56 66)" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2.2"/>
                    <circle cx="-46" cy="80" r="8.5" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2.5"/>
                    <rect x="-64" y="76" width="17" height="6.5" rx="3" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2.2"/>

                    <!-- Braço Direito em Pose -->
                    <ellipse cx="32" cy="40" rx="13" ry="10" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2.8"/>
                    <path d="M 24 46 L 44 68 L 26 84 L 14 64 Z" fill="url(#cdRosaGrad)" stroke="#1b141a" stroke-width="2.8"/>
                    <circle cx="34" cy="82" r="8" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="2.5"/>

                    <!-- Cabeça / Capacete do Crazy Diamond -->
                    <path d="M -21 -14 C -23 14, -13 26, 0 28 C 13 26, 23 14, 21 -14 Z" fill="url(#cdRosaGrad)" stroke="#1b141a" stroke-width="3"/>
                    <path d="M -23 -8 L -21 -40 C -11 -34, -4 -34, 0 -40 C 4 -34, 11 -34, 21 -40 L 23 -8 C 13 -14, -13 -14, -23 -8 Z" 
                          fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="3" stroke-linejoin="round"/>
                    <path d="M -20 -8 L 20 -8 L 15 5 L 0 0 L -15 5 Z" fill="#2b2d42" stroke="#1b141a" stroke-width="2.4"/>
                    <ellipse cx="-8.5" cy="-2" rx="3.8" ry="2.2" fill="#fff3b0"/>
                    <ellipse cx="8.5" cy="-2" rx="3.8" ry="2.2" fill="#fff3b0"/>
                    <path d="M 0 26 C -6 20, -6 14, 0 18 C 6 14, 6 20, 0 26 Z" fill="url(#cdAzulGrad)" stroke="#1b141a" stroke-width="1.8"/>
                </g>
            </g>
        </svg>
        """