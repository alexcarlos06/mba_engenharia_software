/* === Paradigma logico com Prolog === */

/* Fatos: afirmacoes conhecidas pelo programa. */
pai(jose, maria).
pai(jose, joao).
mae(ana, maria).
mae(ana, joao).
pai(marcos, jose).
mae(clarice, jose).
pai(pedro, ana).
mae(renata, ana).

/* Regras: consultas derivadas a partir dos fatos. */
eh_pai(Pai, Filho) :-
    pai(Pai, Filho).

eh_mae(Mae, Filho) :-
    mae(Mae, Filho).

/* Duas pessoas sao irmaos quando compartilham pai e mae e nao sao a mesma pessoa. */
irmao(Irmao1, Irmao2) :-
    pai(Pai, Irmao1),
    pai(Pai, Irmao2),
    mae(Mae, Irmao1),
    mae(Mae, Irmao2),
    Irmao1 \= Irmao2.

/* Avo paterno: alguem e pai do pai ou da mae de outra pessoa. */
avo(Avo, Neto) :-
    pai(Avo, Pessoa),
    pai(Pessoa, Neto).

avo(Avo, Neto) :-
    pai(Avo, Pessoa),
    mae(Pessoa, Neto).

/* Avo materna: alguem e mae do pai ou da mae de outra pessoa. */
avo(Avo, Neto) :-
    mae(Avo, Pessoa),
    pai(Pessoa, Neto).

avo(Avo, Neto) :-
    mae(Avo, Pessoa),
    mae(Pessoa, Neto).
