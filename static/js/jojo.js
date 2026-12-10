document.addEventListener("DOMContentLoaded", () => {
    const telaEntrada = document.getElementById("tela-entrada");
    const btnAbrirCortina = document.getElementById("btn-abrir-cortina");
    const camadaMenacing = document.getElementById("camada-menacing");
    const btnStand = document.getElementById("btn-stand");
    const crazyDiamondStand = document.getElementById("crazy-diamond-stand");
    const btnGorro = document.getElementById("btn-gorro");
    const btnPresente = document.getElementById("btn-presente");
    const balaoFala = document.getElementById("balao-fala");
    const gorroNatal = document.getElementById("gorro-natal-josuke");
    const grupoPresente = document.getElementById("grupo-presente");

    const overlayTbc = document.getElementById("overlay-tbc");
    const btnSairTbc = document.getElementById("btn-sair-tbc");

    const modalMinigame = document.getElementById("modal-minigame");
    const janelaManga = document.querySelector(".janela-manga");
    const btnFecharModal = document.getElementById("btn-fechar-modal");
    const btnProximaFala = document.getElementById("btn-proxima-fala");
    const btnEncerrarJojo = document.getElementById("btn-encerrar-jojo");
    const btnRepetirDesfile = document.getElementById("btn-repetir-desfile");
    const faseMinigame = document.getElementById("fase-minigame");
    const faseRecompensa = document.getElementById("fase-recompensa");
    const arenaCoracoes = document.getElementById("arena-coracoes");
    const barraFill = document.getElementById("barra-progresso-fill");
    const textoProgresso = document.getElementById("texto-progresso");
    const balaoDesfile = document.getElementById("balao-desfile");
    const tituloDesfile = document.getElementById("titulo-desfile");
    const svgPalcoFinal = document.getElementById("svg-palco-final");
    const coracaoGigante = document.getElementById("coracao-gigante-final");
    const ondaZaWarudo = document.getElementById("onda-za-warudo");

    const dioCorpoNocaute = document.getElementById("dio-corpo-nocaute");
    const dioOlhosNormais = document.getElementById("dio-olhos-normais");
    const dioOlhosKo = document.getElementById("dio-olhos-ko");
    const dioEstrelasKo = document.getElementById("dio-estrelas-ko");

    const auraJojoVoce = document.getElementById("aura-jojo-voce");
    const voceMenacingLado = document.getElementById("voce-menacing-lado");
    const linhasAcaoManga = document.getElementById("linhas-acao-manga");

    let falasDiscurso = [];
    try {
        const scriptDados = document.getElementById("dados-discurso");
        if (scriptDados) {
            falasDiscurso = JSON.parse(scriptDados.textContent);
        }
    } catch (e) {
        falasDiscurso = ["Feliz Natal e um ótimo 2027, Esther! Eu te amo!"];
    }

    let indiceFalaAtual = 0;
    let audioCtx = null;

    function garantirAudio() {
        if (!audioCtx) {
            const AudioContext = window.AudioContext || window.webkitAudioContext;
            audioCtx = new AudioContext();
        }
        if (audioCtx.state === "suspended") {
            audioCtx.resume();
        }
    }

    function tocarTrilhaEntrada() {
        try {
            garantirAudio();
            const agora = audioCtx.currentTime;
            const melodia = [
                { f: 329.63, t: 0.00, d: 0.22 },
                { f: 392.00, t: 0.24, d: 0.22 },
                { f: 493.88, t: 0.48, d: 0.28 },
                { f: 587.33, t: 0.78, d: 0.24 },
                { f: 659.25, t: 1.04, d: 0.55 },
                { f: 587.33, t: 1.62, d: 0.22 },
                { f: 659.25, t: 1.86, d: 0.25 },
                { f: 783.99, t: 2.14, d: 0.75 }
            ];

            melodia.forEach(nota => {
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = "triangle";
                osc.frequency.setValueAtTime(nota.f, agora + nota.t);

                gain.gain.setValueAtTime(0.001, agora + nota.t);
                gain.gain.linearRampToValueAtTime(0.22, agora + nota.t + 0.03);
                gain.gain.exponentialRampToValueAtTime(0.001, agora + nota.t + nota.d + 0.15);

                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start(agora + nota.t);
                osc.stop(agora + nota.t + nota.d + 0.2);
            });
        } catch (e) {}
    }

    function tocarSomJoJoPose() {
        try {
            garantirAudio();
            const agora = audioCtx.currentTime;
            const acorde = [220.00, 329.63, 440.00, 659.25];

            acorde.forEach((freq, idx) => {
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = idx % 2 === 0 ? "sawtooth" : "triangle";
                osc.frequency.setValueAtTime(freq, agora);

                gain.gain.setValueAtTime(0.14, agora);
                gain.gain.exponentialRampToValueAtTime(0.001, agora + 0.55);

                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start(agora);
                osc.stop(agora + 0.6);
            });
        } catch (e) {}
    }

    function tocarSomInvocacaoCrazyDiamond() {
        try {
            garantirAudio();
            const agora = audioCtx.currentTime;

            const oscEnergia = audioCtx.createOscillator();
            const gainEnergia = audioCtx.createGain();
            oscEnergia.type = "sawtooth";
            oscEnergia.frequency.setValueAtTime(110, agora);
            oscEnergia.frequency.exponentialRampToValueAtTime(440, agora + 0.35);

            gainEnergia.gain.setValueAtTime(0.22, agora);
            gainEnergia.gain.exponentialRampToValueAtTime(0.005, agora + 0.45);

            oscEnergia.connect(gainEnergia);
            gainEnergia.connect(audioCtx.destination);
            oscEnergia.start(agora);
            oscEnergia.stop(agora + 0.48);

            const cristais = [587.33, 783.99, 987.77, 1174.66, 1567.98];
            cristais.forEach((freq, idx) => {
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = "sine";
                osc.frequency.setValueAtTime(freq, agora + 0.12 + idx * 0.065);

                gain.gain.setValueAtTime(0.2, agora + 0.12 + idx * 0.065);
                gain.gain.exponentialRampToValueAtTime(0.001, agora + 0.12 + idx * 0.065 + 0.45);

                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start(agora + 0.12 + idx * 0.065);
                osc.stop(agora + 0.12 + idx * 0.065 + 0.5);
            });
        } catch (e) {}
    }

    function tocarSomToBeContinued() {
        try {
            garantirAudio();
            const agora = audioCtx.currentTime;
            const riff = [
                { f: 329.63, t: 0.00, d: 0.16 },
                { f: 369.99, t: 0.18, d: 0.16 },
                { f: 392.00, t: 0.36, d: 0.16 },
                { f: 493.88, t: 0.54, d: 0.22 },
                { f: 392.00, t: 0.78, d: 0.16 },
                { f: 369.99, t: 0.96, d: 0.16 },
                { f: 329.63, t: 1.14, d: 0.32 },
                { f: 246.94, t: 1.50, d: 0.45 },
                { f: 329.63, t: 1.98, d: 0.90 }
            ];

            riff.forEach(nota => {
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = "triangle";
                osc.frequency.setValueAtTime(nota.f, agora + nota.t);

                gain.gain.setValueAtTime(0.26, agora + nota.t);
                gain.gain.exponentialRampToValueAtTime(0.001, agora + nota.t + nota.d + 0.12);

                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start(agora + nota.t);
                osc.stop(agora + nota.t + nota.d + 0.15);
            });
        } catch (e) {}
    }

    function tocarSomZaWarudo() {
        try {
            garantirAudio();
            const agora = audioCtx.currentTime;

            const oscGrave = audioCtx.createOscillator();
            const gainGrave = audioCtx.createGain();
            oscGrave.type = "sawtooth";
            oscGrave.frequency.setValueAtTime(190, agora);
            oscGrave.frequency.exponentialRampToValueAtTime(28, agora + 1.15);

            gainGrave.gain.setValueAtTime(0.35, agora);
            gainGrave.gain.exponentialRampToValueAtTime(0.01, agora + 1.25);

            oscGrave.connect(gainGrave);
            gainGrave.connect(audioCtx.destination);
            oscGrave.start(agora);
            oscGrave.stop(agora + 1.3);

            const oscAgudo = audioCtx.createOscillator();
            const gainAgudo = audioCtx.createGain();
            oscAgudo.type = "triangle";
            oscAgudo.frequency.setValueAtTime(980, agora);
            oscAgudo.frequency.exponentialRampToValueAtTime(95, agora + 0.85);

            gainAgudo.gain.setValueAtTime(0.22, agora);
            gainAgudo.gain.exponentialRampToValueAtTime(0.005, agora + 0.9);

            oscAgudo.connect(gainAgudo);
            gainAgudo.connect(audioCtx.destination);
            oscAgudo.start(agora);
            oscAgudo.stop(agora + 0.95);

            for (let i = 0; i < 4; i++) {
                const tTick = agora + 1.3 + i * 0.65;
                const oscTick = audioCtx.createOscillator();
                const gainTick = audioCtx.createGain();
                oscTick.type = "square";
                oscTick.frequency.setValueAtTime(i % 2 === 0 ? 750 : 580, tTick);
                gainTick.gain.setValueAtTime(0.08, tTick);
                gainTick.gain.exponentialRampToValueAtTime(0.001, tTick + 0.06);
                oscTick.connect(gainTick);
                gainTick.connect(audioCtx.destination);
                oscTick.start(tTick);
                oscTick.stop(tTick + 0.07);
            }
        } catch (e) {}
    }

    function invocarStandVisual() {
        if (!crazyDiamondStand) return;
        crazyDiamondStand.classList.remove("stand-invocacao");
        void crazyDiamondStand.offsetWidth;
        crazyDiamondStand.classList.add("stand-invocacao");
        for (let i = 0; i < 6; i++) setTimeout(criarOnomatopeia, i * 80);
    }

    if (btnAbrirCortina && telaEntrada) {
        btnAbrirCortina.addEventListener("click", () => {
            tocarTrilhaEntrada();
            telaEntrada.classList.add("aberta");

            setTimeout(() => {
                invocarStandVisual();
                tocarSomInvocacaoCrazyDiamond();
            }, 550);

            setTimeout(() => {
                telaEntrada.classList.add("removida");
            }, 1350);
        });
    }

    const simbolosJojo = ["ゴ", "ゴゴ"];

    function criarOnomatopeia() {
        const span = document.createElement("span");
        span.className = "katakana-menacing";
        span.textContent = simbolosJojo[Math.floor(Math.random() * simbolosJojo.length)];
        span.style.left = `${Math.random() * window.innerWidth}px`;
        span.style.top = `${Math.random() * window.innerHeight}px`;
        span.style.fontSize = `${Math.floor(Math.random() * 16) + 16}px`;

        camadaMenacing.appendChild(span);
        setTimeout(() => span.remove(), 3600);
    }

    setInterval(criarOnomatopeia, 1800);

    if (btnStand) {
        btnStand.addEventListener("click", () => {
            tocarSomInvocacaoCrazyDiamond();
            invocarStandVisual();
            balaoFala.textContent = "\"Crazy Diamond! Dorararara!\"";
        });
    }

    btnGorro.addEventListener("click", () => {
        const visivel = gorroNatal.classList.contains("gorro-visivel");
        if (visivel) {
            gorroNatal.classList.remove("gorro-visivel");
            gorroNatal.classList.add("gorro-oculto");
            balaoFala.textContent = "\"Assim dá para ver o topete por inteiro.\"";
        } else {
            gorroNatal.classList.remove("gorro-oculto");
            gorroNatal.classList.add("gorro-visivel");
            balaoFala.textContent = "\"Gorro colocado. Gureto daze.\"";
        }
    });

    let coracoesRestaurados = 0;
    const META_CORACOES = 8;
    let intervaloSpawn = null;

    btnPresente.addEventListener("click", () => {
        garantirAudio();
        grupoPresente.classList.remove("sacudir-presente");
        void grupoPresente.offsetWidth;
        grupoPresente.classList.add("sacudir-presente");
        balaoFala.textContent = "\"Crazy Diamond! Vamos abrir esse presente.\"";

        setTimeout(() => {
            iniciarMinigame();
        }, 450);
    });

    function iniciarMinigame() {
        coracoesRestaurados = 0;
        atualizarProgresso();
        arenaCoracoes.innerHTML = "";

        faseMinigame.classList.remove("hidden");
        faseRecompensa.classList.add("hidden");
        modalMinigame.classList.remove("hidden");

        for (let i = 0; i < 3; i++) spawnCoracaoAlvo();
        clearInterval(intervaloSpawn);
        intervaloSpawn = setInterval(() => {
            if (arenaCoracoes.children.length < 5) {
                spawnCoracaoAlvo();
            }
        }, 750);
    }

    function spawnCoracaoAlvo() {
        const coracao = document.createElement("div");
        coracao.className = "coracao-alvo";
        coracao.textContent = "♥";

        const maxX = Math.max(40, arenaCoracoes.clientWidth - 65);
        const maxY = Math.max(40, arenaCoracoes.clientHeight - 65);
        const posX = Math.floor(Math.random() * maxX) + 10;
        const posY = Math.floor(Math.random() * maxY) + 10;

        coracao.style.left = `${posX}px`;
        coracao.style.top = `${posY}px`;

        coracao.addEventListener("click", () => {
            coracoesRestaurados++;
            mostrarEfeitoDora(posX, posY);
            coracao.remove();
            atualizarProgresso();

            if (coracoesRestaurados >= META_CORACOES) {
                clearInterval(intervaloSpawn);
                setTimeout(desbloquearRecompensa, 400);
            } else {
                spawnCoracaoAlvo();
            }
        });

        arenaCoracoes.appendChild(coracao);
    }

    function mostrarEfeitoDora(x, y) {
        const dora = document.createElement("span");
        dora.className = "efeito-dora-texto";
        const gritos = ["DORA!", "DORARA!", "GURETO!"];
        dora.textContent = gritos[Math.floor(Math.random() * gritos.length)];
        dora.style.left = `${x}px`;
        dora.style.top = `${y}px`;
        arenaCoracoes.appendChild(dora);
        setTimeout(() => dora.remove(), 700);
    }

    function atualizarProgresso() {
        const pct = Math.min(100, (coracoesRestaurados / META_CORACOES) * 100);
        barraFill.style.width = `${pct}%`;
        textoProgresso.textContent = `${coracoesRestaurados} / ${META_CORACOES}`;
    }

    const roteiroDesfile = [
        {
            ids: ["char-jonathan", "char-speedwagon"],
            frase: "Jonathan & Speedwagon: \"Abrindo o palco com honra de cavalheiro. Feliz Natal, Esther!\""
        },
        {
            ids: ["char-joseph", "char-caesar"],
            frase: "Joseph & Caesar: \"Sua próxima frase vai ser: 'Que surpresa boa!' Acertamos?\""
        },
        {
            ids: ["char-jotaro", "char-kakyoin"],
            frase: "Jotaro & Kakyoin: \"Yare yare... O dono dessa homenagem já vai entrar no palco.\""
        },
        {
            ids: ["char-josuke-final", "char-okuyasu"],
            frase: "Josuke & Okuyasu: \"Oi, Josuke! Tudo pronto aqui! Pode entrar, meu mano!\""
        }
    ];

    let execucaoAtual = 0;

    function desbloquearRecompensa() {
        faseMinigame.classList.add("hidden");
        faseRecompensa.classList.remove("hidden");
        executarCoreografiaFinal();
    }

    function nocautearDio() {
        if (dioCorpoNocaute) dioCorpoNocaute.classList.add("dio-nocauteado");
        if (dioOlhosNormais) dioOlhosNormais.style.display = "none";
        if (dioOlhosKo) dioOlhosKo.style.display = "inline";
        if (dioEstrelasKo) dioEstrelasKo.style.display = "inline";
    }

    function resetarDio() {
        if (dioCorpoNocaute) dioCorpoNocaute.classList.remove("dio-nocauteado");
        if (dioOlhosNormais) dioOlhosNormais.style.display = "inline";
        if (dioOlhosKo) dioOlhosKo.style.display = "none";
        if (dioEstrelasKo) dioEstrelasKo.style.display = "none";
    }

    function aplicarJojoPose(indice) {
        const voceAtor = document.getElementById("char-voce");
        if (!voceAtor) return;

        voceAtor.classList.remove("jojo-pose-1", "jojo-pose-2", "jojo-pose-3", "jojo-pose-4");

        const ehUltima = indice === falasDiscurso.length - 1 && falasDiscurso.length > 1;
        const numeroPose = ehUltima ? 4 : ((indice % 3) + 1);

        voceAtor.classList.add("falando-discurso", `jojo-pose-${numeroPose}`);

        if (auraJojoVoce) auraJojoVoce.className.baseVal = "aura-visivel";
        if (voceMenacingLado) voceMenacingLado.className.baseVal = "aura-visivel";
        if (linhasAcaoManga) linhasAcaoManga.className.baseVal = "linhas-acao-visiveis";

        tocarSomJoJoPose();
        for (let i = 0; i < 4; i++) setTimeout(criarOnomatopeia, i * 90);
    }

    function iniciarDiscursoDoPersonagem() {
        indiceFalaAtual = 0;
        svgPalcoFinal.classList.add("palco-todos-olhando");
        balaoDesfile.classList.add("modo-discurso");
        tituloDesfile.textContent = "PARA VOCÊ, ESTHER";
        mostrarFalaDiscurso();
    }

    function mostrarFalaDiscurso() {
        const texto = falasDiscurso[indiceFalaAtual] || "";
        balaoDesfile.textContent = `Você: "${texto}"`;
        aplicarJojoPose(indiceFalaAtual);

        if (indiceFalaAtual < falasDiscurso.length - 1) {
            btnProximaFala.classList.remove("hidden");
            btnEncerrarJojo.classList.add("hidden");
        } else {
            btnProximaFala.classList.add("hidden");
            btnEncerrarJojo.classList.remove("hidden");
        }
        btnRepetirDesfile.classList.remove("hidden");
    }

    btnProximaFala.addEventListener("click", () => {
        if (indiceFalaAtual < falasDiscurso.length - 1) {
            indiceFalaAtual++;
            mostrarFalaDiscurso();
        }
    });

    async function executarCoreografiaFinal() {
        execucaoAtual++;
        const idDestaExecucao = execucaoAtual;

        btnRepetirDesfile.classList.add("hidden");
        btnProximaFala.classList.add("hidden");
        btnEncerrarJojo.classList.add("hidden");
        balaoDesfile.classList.remove("modo-discurso");
        svgPalcoFinal.classList.remove("palco-todos-olhando");
        resetarDio();

        if (auraJojoVoce) auraJojoVoce.className.baseVal = "aura-oculta";
        if (voceMenacingLado) voceMenacingLado.className.baseVal = "aura-oculta";
        if (linhasAcaoManga) linhasAcaoManga.className.baseVal = "linhas-acao-ocultas";

        tituloDesfile.textContent = "ATO I: O PALCO DE MORIOH";
        janelaManga.classList.remove("tempo-parado");
        ondaZaWarudo.className.baseVal = "onda-oculta";
        document.querySelectorAll(".ator-jojo").forEach(el => {
            el.classList.remove(
                "entrou",
                "fazendo-pose",
                "falando-discurso",
                "jojo-pose-1",
                "jojo-pose-2",
                "jojo-pose-3",
                "jojo-pose-4"
            );
        });
        const josukeAtor = document.getElementById("char-josuke-final");
        josukeAtor.classList.remove("josuke-resgate");

        coracaoGigante.className.baseVal = "coracao-teatro-oculto";

        for (const etapa of roteiroDesfile) {
            if (idDestaExecucao !== execucaoAtual) return;

            balaoDesfile.textContent = etapa.frase;
            etapa.ids.forEach(id => {
                const ator = document.getElementById(id);
                if (ator) ator.classList.add("entrou", "fazendo-pose");
            });

            for (let i = 0; i < 3; i++) setTimeout(criarOnomatopeia, i * 120);
            await new Promise(r => setTimeout(r, 3600));
            if (idDestaExecucao !== execucaoAtual) return;

            etapa.ids.forEach(id => {
                const ator = document.getElementById(id);
                if (ator) ator.classList.remove("fazendo-pose");
            });
        }

        tituloDesfile.textContent = "ATO II: A SUA DECLARAÇÃO";
        const voceAtor = document.getElementById("char-voce");
        voceAtor.classList.add("entrou", "fazendo-pose");
        coracaoGigante.className.baseVal = "coracao-no-centro";
        balaoDesfile.textContent = "Você: \"Esther, eu te amo demais! Você é tudo para mim... espera, cadê ela?!\"";
        await new Promise(r => setTimeout(r, 4200));
        if (idDestaExecucao !== execucaoAtual) return;
        voceAtor.classList.remove("fazendo-pose");

        tituloDesfile.textContent = "ATO III: ZA WARUDO! TOKI YO TOMARE!";
        tocarSomZaWarudo();
        janelaManga.classList.add("tempo-parado");
        ondaZaWarudo.className.baseVal = "onda-expandindo";

        const dioAtor = document.getElementById("char-dio");
        dioAtor.classList.add("entrou", "fazendo-pose");
        coracaoGigante.className.baseVal = "coracao-roubado-dio";
        balaoDesfile.textContent = "DIO: \"WRYYYY! Parei o tempo e peguei o coração dela para mim! Ninguém me alcança!\"";
        await new Promise(r => setTimeout(r, 4200));
        if (idDestaExecucao !== execucaoAtual) return;

        janelaManga.classList.remove("tempo-parado");
        dioAtor.classList.remove("fazendo-pose");
        tocarSomInvocacaoCrazyDiamond();

        tituloDesfile.textContent = "ATO IV: CRAZY DIAMOND! DORARARARA!";
        josukeAtor.classList.add("josuke-resgate", "fazendo-pose");
        balaoDesfile.textContent = "Josuke: \"DORARARARA! Ninguém estraga a declaração do meu amigo! Devolve isso agora!\"";
        await new Promise(r => setTimeout(r, 2400));
        if (idDestaExecucao !== execucaoAtual) return;

        nocautearDio();
        await new Promise(r => setTimeout(r, 1400));
        if (idDestaExecucao !== execucaoAtual) return;

        josukeAtor.classList.remove("josuke-resgate", "fazendo-pose");
        coracaoGigante.className.baseVal = "coracao-no-centro";

        for (let i = 0; i < 8; i++) {
            setTimeout(criarOnomatopeia, i * 90);
        }

        iniciarDiscursoDoPersonagem();
    }

    btnRepetirDesfile.addEventListener("click", executarCoreografiaFinal);

    if (btnEncerrarJojo && overlayTbc) {
        btnEncerrarJojo.addEventListener("click", () => {
            tocarSomToBeContinued();
            document.body.classList.add("modo-tbc");
            overlayTbc.classList.remove("hidden");
        });
    }

    if (btnSairTbc && overlayTbc) {
        btnSairTbc.addEventListener("click", () => {
            document.body.classList.remove("modo-tbc");
            overlayTbc.classList.add("hidden");
        });
    }

    function fecharModal() {
        execucaoAtual++;
        clearInterval(intervaloSpawn);
        janelaManga.classList.remove("tempo-parado");
        modalMinigame.classList.add("hidden");
    }

    btnFecharModal.addEventListener("click", fecharModal);
});