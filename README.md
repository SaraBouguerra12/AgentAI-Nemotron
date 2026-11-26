# AgentAI-Nemotron

![Python](https://img.shields.io/badge/Python-3.10--3.13-blue)
![NVIDIA](https://img.shields.io/badge/NVIDIA-Nemotron-76B900)
![CrewAI](https://img.shields.io/badge/CrewAI-multi--agent-orange)
![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4)

**Agents IA avec NVIDIA Nemotron, CrewAI et Google ADK** : un seul modèle, plusieurs frameworks, cinq architectures multi-agents.

Ce projet (Hands-on) montre comment faire fonctionner le SDK OpenAI, CrewAI et Google ADK avec **le même modèle**, NVIDIA Nemotron, servi par l'API catalogue de NVIDIA au format compatible OpenAI.

---

## Sommaire

1. [Présentation](#présentation)
2. [Architecture](#architecture)
3. [Structure du projet](#structure-du-projet)
4. [Prérequis](#prérequis)
5. [Installation](#installation)
6. [Configuration](#configuration)
7. [Utilisation](#utilisation)
8. [Détail des labs](#détail-des-labs)
9. [Résultats observés](#résultats-observés)
10. [Sécurité](#sécurité)
11. [Dépannage](#dépannage)
12. [Auteure](#auteure)

---

## Présentation

NVIDIA expose Nemotron avec le même format d'API qu'OpenAI. Il suffit donc de changer l'adresse de base (`base_url`) pour que chaque bibliothèque communique avec le même modèle.

- **Une seule API** : toutes les bibliothèques utilisent le même endpoint et le même modèle.
- **Mode réflexion** : Nemotron peut raisonner avant de répondre. Le raisonnement arrive dans un champ séparé (`reasoning_content`) et peut être affiché.
- **Clé personnelle** : chaque utilisateur emploie sa propre clé gratuite de [build.nvidia.com](https://build.nvidia.com), stockée dans un fichier `.env` privé.

## Architecture

```
Labs 0-1 : SDK OpenAI ─┐
Lab 2    : CrewAI     ─┼──►  API NVIDIA (endpoint compatible OpenAI)  ──►  Nemotron 3.5 Super VL
Lab 3    : Google ADK ─┘
```

## Structure du projet

```
AgentAI-Nemotron/
├── common.py                 # Configuration partagée (.env, clé, modèle, URL)
├── adk_common.py             # Utilitaires ADK (modèle LiteLLM, exécution, état)
├── lab0_1_openai_sdk.py      # SDK OpenAI + mode réflexion
├── lab2_crewai.py            # CrewAI : chercheur -> rédacteur -> éditeur
├── lab3a_hierarchy.py        # ADK : coordinateur et délégation
├── lab3b_loop.py             # ADK : boucle jusqu'à une condition
├── lab3c_sequential.py       # ADK : pipeline séquentiel et état partagé
├── lab3d_parallel.py         # ADK : fan-out puis fusion
├── lab3e_agent_as_tool.py    # ADK : agent utilisé comme outil
├── requirements.txt          # Dépendances Python
├── .env.example              # Modèle de configuration
└── .gitignore                # Exclut .env, venv, caches
```

## Prérequis

- Python 3.10 à 3.13 (testé avec 3.11)
- Un compte gratuit sur [build.nvidia.com](https://build.nvidia.com) et une clé API
- Git

## Installation

```powershell
git clone https://github.com/SaraBouguerra12/AgentAI-Nemotron.git
cd AgentAI-Nemotron

python -m venv venv
.\venv\Scripts\Activate.ps1      # Windows PowerShell
# source venv/bin/activate       # macOS / Linux

pip install -r requirements.txt
```

> Si PowerShell bloque l'activation : `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

## Configuration

Copiez le modèle de configuration puis renseignez vos valeurs :

```powershell
copy .env.example .env
notepad .env
```

```env
NVIDIA_API_KEY=nvapi-...                      # votre clé personnelle
NVIDIA_BASE_URL=https://integrate.api.nvidia.com/v1
NEMOTRON_MODEL=nvidia/nemotron-3.5-super-vl-120b-a12b
```

Pour lister les modèles Nemotron accessibles avec votre clé :

```powershell
$key = "VOTRE_CLE"
Invoke-RestMethod -Uri "https://integrate.api.nvidia.com/v1/models" -Headers @{Authorization="Bearer $key"} |
  Select-Object -ExpandProperty data | Where-Object { $_.id -like "*nemotron*" } | Select-Object id
```

## Utilisation

Lancez les labs dans l'ordre :

```powershell
python lab0_1_openai_sdk.py
python lab2_crewai.py
python lab3a_hierarchy.py
python lab3b_loop.py
python lab3c_sequential.py
python lab3d_parallel.py
python lab3e_agent_as_tool.py
```

## Détail des labs

### Labs 0-1 : SDK OpenAI

Appel en streaming avec le mode réflexion activé. Le raisonnement et la réponse finale sont affichés séparément.

### Lab 2 : CrewAI, du chercheur au rédacteur

Chaque agent est défini par un rôle, un objectif et un contexte. Les tâches s'exécutent dans l'ordre, et chacune reçoit la sortie de la précédente.

| Tâche | Agent | Résultat |
|---|---|---|
| 1. Recherche | Senior Research Analyst | Résumé des 3 principales tendances de l'IA |
| 2. Rédaction | Technical Content Writer | Article de blog d'environ 500 mots |
| 3. Relecture | Senior Editor | Remarques et version corrigée (modèle critique-relecteur) |

### Lab 3 : Google ADK

| Lab | Concept | Idée clé |
|---|---|---|
| **3a** Hiérarchie | Délégation | Le LLM du coordinateur lit la description de chaque enfant et transfère au plus adapté. Un enfant peut être du code pur, sans LLM. |
| **3b** Boucle | `LoopAgent` | Le modèle propose, le code vérifie. Arrêt dès que le slogan fait 8 mots ou moins, ou après 5 tours. |
| **3c** Séquentiel | `SequentialAgent` | Ordre fixe, sans LLM de routage. Les données passent par l'état de session (`data`). |
| **3d** Parallèle | `ParallelAgent` | Deux fetchers simultanés (météo, actualités), chacun avec son outil et sa clé d'état, puis un rédacteur fusionne. |
| **3e** Agent-outil | `AgentTool` | Le parent garde la main : il appelle l'agent enfant comme une fonction et récupère le résultat. |

## Résultats observés

- **3a** : « Please greet me » est traité par `greeter` (LLM), et « Run the nightly backup » par `task_executor` (code, sans LLM).
- **3b** : le compteur en code a corrigé l'estimation du modèle (le modèle annonçait 7 mots, le code en a compté 8). Cela illustre le principe « le modèle propose, le code vérifie ».
- **3c** : l'état de session contient `data` (cinq faits) puis `summary`.
- **3d** : l'état contient `weather` et `news`, fusionnés dans un briefing final.
- **3e** : l'agent `artist` appelle `image_generator` et conserve le contrôle de la conversation.

> Les outils météo, actualités et génération d'image sont **simulés** à des fins pédagogiques.

## Sécurité

- Le fichier `.env` contient votre clé : il est exclu du dépôt par `.gitignore`. **Ne le publiez jamais.**
- Si une clé a été exposée, supprimez-la sur build.nvidia.com et générez-en une nouvelle.

## Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| `403 Authorization failed` | Clé mal copiée (par exemple `nvapi-nvapi-`) ou invalide | Vérifier `.env`, régénérer la clé |
| `404` ou modèle introuvable | Identifiant de modèle incorrect | Lister les modèles (voir Configuration) |
| `429` | Limite de requêtes de la clé gratuite | Attendre une minute et relancer |
| `ModuleNotFoundError` | Dépendances absentes ou venv non activé | Activer le venv, relancer `pip install -r requirements.txt` |
| `DeprecationWarning` (ADK) | Agents de workflow en cours de remplacement | Sans effet sur ce lab |

## Auteure

**Sara Bouguerra** : [@SaraBouguerra12](https://github.com/SaraBouguerra12)
