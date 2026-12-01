import tkinter as tk
from time import perf_counter


class Cronometro:
    def __init__(self, janela: tk.Tk) -> None:
        self.janela = janela
        self.janela.title("Cronômetro")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#2B2B2B")

        self.tempo_decorrido = 0.0
        self.inicio = 0.0
        self.executando = False
        self.callback_id = None

        self.visor = tk.StringVar(value="00:00:00.00")
        tk.Label(
            janela,
            textvariable=self.visor,
            font=("Arial", 32),
            bg="#2B2B2B",
            fg="white",
            padx=20,
            pady=20,
        ).grid(row=0, column=0, columnspan=3)

        tk.Button(
            janela, text="Iniciar", width=10, command=self.iniciar
        ).grid(row=1, column=0, padx=5, pady=10)
        tk.Button(
            janela, text="Pausar", width=10, command=self.pausar
        ).grid(row=1, column=1, padx=5, pady=10)
        tk.Button(
            janela, text="Zerar", width=10, command=self.zerar
        ).grid(row=1, column=2, padx=5, pady=10)

    def atualizar(self) -> None:
        if not self.executando:
            return

        total = self.tempo_decorrido + (perf_counter() - self.inicio)
        centesimos = int(total * 100)
        horas, resto = divmod(centesimos, 360000)
        minutos, resto = divmod(resto, 6000)
        segundos, centesimos = divmod(resto, 100)
        self.visor.set(f"{horas:02}:{minutos:02}:{segundos:02}.{centesimos:02}")
        self.callback_id = self.janela.after(50, self.atualizar)

    def iniciar(self) -> None:
        if self.executando:
            return

        self.inicio = perf_counter()
        self.executando = True
        self.atualizar()

    def pausar(self) -> None:
        if not self.executando:
            return

        self.tempo_decorrido += perf_counter() - self.inicio
        self.executando = False
        if self.callback_id is not None:
            self.janela.after_cancel(self.callback_id)
            self.callback_id = None
        self.atualizar_visor()

    def zerar(self) -> None:
        self.executando = False
        if self.callback_id is not None:
            self.janela.after_cancel(self.callback_id)
            self.callback_id = None

        self.tempo_decorrido = 0.0
        self.inicio = 0.0
        self.visor.set("00:00:00.00")

    def atualizar_visor(self) -> None:
        centesimos = int(self.tempo_decorrido * 100)
        horas, resto = divmod(centesimos, 360000)
        minutos, resto = divmod(resto, 6000)
        segundos, centesimos = divmod(resto, 100)
        self.visor.set(f"{horas:02}:{minutos:02}:{segundos:02}.{centesimos:02}")


if __name__ == "__main__":
    janela = tk.Tk()
    Cronometro(janela)
    janela.mainloop()
