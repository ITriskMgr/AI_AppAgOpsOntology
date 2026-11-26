# -*- coding: utf-8 -*-
"""Terms kept from the AI_Ontology_v0.1.0 package (English labels and definitions are read from the package itself).
Row: key | label_fr | definition_fr | superclasses (comma list; o:/p:/d:/g:/i:/n:/l:/v: = AgentFlow+ core module) | area
Dropped or merged terms are listed in ZIP_MERGED with the reason (used by docs/design-notes.md)."""

# Core module prefixes: o organization, p process, d ai_delivery, g governance, i information, n integration, l lifecycle, v discovery
ZIP_CLASSES = """
Artifact|Artefact|Élément d'information ou de logiciel identifiable qui peut être utilisé, publié ou produit.|Thing|Foundation
Occurrence|Occurrence|Événement doté d'une identité d'exécution distincte, observé à un moment précis.|Thing|Foundation
Environment|Environnement|Contexte d'exécution doté de ressources, d'une configuration et de limites d'accès particulières.|Thing|Foundation
Capability|Capacité|Aptitude exprimée indépendamment de l'implémentation qui la réalise.|Thing|Foundation
AIApplication|Application d'IA|Système logiciel versionnable qui offre un cas d'usage fondé sur l'IA.|Artifact|Application design
Adapter|Adaptateur|Modification économe en paramètres destinée à un modèle de base compatible.|Artifact|Models and data
AgentHarness|Banc d'agent|Banc d'exécution qui coordonne les étapes de l'agent, l'accès aux outils et l'arrêt.|Harness|Application design
AgentInstance|Instance d'agent|Acteur logiciel instancié qui exécute un agent configuré, avec sa propre identité d'exécution.|Thing|Application design
AgentMessage|Message d'agent|Message échangé entre des acteurs lors d'une interaction multi-agents.|Artifact|Development and lifecycle
AgentRun|Exécution d'agent|Une exécution menée par une instance d'agent.|Occurrence|Operations
AnnotationScheme|Schéma d'annotation|Règles ou vocabulaire servant à attribuer des étiquettes aux données.|Artifact|Models and data
ModelArchitecture|Architecture de modèle|Conception structurelle d'un modèle, y compris l'agencement de ses composants.|Artifact|Models and data
Benchmark|Banc d'essai|Tâches d'évaluation, données et procédure de notation définies.|Artifact|Research and evaluation
BuildRun|Exécution de construction|Exécution qui assemble une version à partir d'intrants identifiés.|Occurrence|Development and lifecycle
Checkpoint|Point de contrôle|État sauvegardé d'un modèle à une étape d'entraînement identifiée.|Artifact|Models and data
ComputeResource|Ressource de calcul|Capacité de calcul décrite par des attributs matériels ou d'allocation.|Artifact|Models and data
Configuration|Configuration|Paramètres versionnés qui commandent le comportement d'exécution ou d'expérience.|Artifact|Application design
ConsentRecord|Enregistrement de consentement|Preuve décrivant l'autorisation d'un usage de données déclaré.|Artifact|Governance and assurance
ContextSnapshot|Instantané de contexte|Enregistrement des intrants réellement assemblés pour une inférence.|Artifact|Application design
DataPipeline|Pipeline de données|Spécification d'un flux qui collecte, étiquette, transforme ou filtre des enregistrements.|Artifact|Development and lifecycle
DataQualityCheck|Contrôle de qualité des données|Examen de la qualité, des fuites, de la représentativité ou de la contamination des données.|Occurrence|Development and lifecycle
DataStatement|Déclaration sur les données|Documentation de la collecte, de la composition, des droits et des limites des données.|Artifact|Models and data
DatasetSplit|Partition de jeu de données|Sélection identifiée d'enregistrements à laquelle on a attribué un rôle expérimental.|Artifact|Models and data
Delegation|Délégation|Attribution d'un travail à un autre acteur d'exécution.|Occurrence|Development and lifecycle
DependencyManifest|Manifeste de dépendances|Inventaire des logiciels, des modèles et des autres dépendances.|Artifact|Operations
DistillationRun|Exécution de distillation|Entraînement d'un modèle sous la supervision d'un autre modèle.|TrainingRun|Operations
Embedding|Plongement|Représentation vectorielle dérivée d'un intrant.|Artifact|Models and data
EmbeddingModel|Modèle de plongement|Modèle qui produit des représentations vectorielles pour la similarité ou des tâches en aval.|Model|Models and data
EvaluationHarness|Banc d'évaluation|Banc d'exécution qui administre les essais et consigne les résultats d'évaluation.|Harness|Application design
EvaluationRubric|Grille d'évaluation|Critères et repères de notation utilisés par un évaluateur humain ou automatisé.|Artifact|Development and lifecycle
EvaluationRun|Exécution d'évaluation|Exécution qui évalue une cible au regard d'un banc d'essai ou d'une grille.|Occurrence|Research and evaluation
ExperimentalCondition|Condition expérimentale|Spécification d'un traitement ou d'une configuration de comparaison.|Artifact|Research and evaluation
FailureMode|Mode de défaillance|Schéma récurrent de défaillance servant à classer les preuves d'évaluation ou d'incident.|Artifact|Development and lifecycle
FeedbackReview|Revue de rétroaction|Examen de la rétroaction d'utilisateurs, d'évaluateurs ou de parties touchées.|Occurrence|Development and lifecycle
FineTuningRun|Exécution de réglage fin|Entraînement lancé à partir d'un modèle existant pour adapter son comportement.|TrainingRun|Operations
Guardrail|Garde-fou|Mécanisme d'exécution qui vérifie ou contraint un intrant, une action ou un extrant.|Artifact|Development and lifecycle
Harness|Banc d'exécution|Logiciel qui fournit une boucle d'exécution, un contexte et une instrumentation pour une charge de travail.|Artifact|Application design
HumanReview|Revue humaine|Évaluation menée avec un réviseur humain identifié.|Occurrence|Research and evaluation
HyperparameterSet|Jeu d'hyperparamètres|Configuration du taux d'apprentissage, de l'optimiseur, de la taille de lot ou d'autres choix d'entraînement.|Artifact|Development and lifecycle
Hypothesis|Hypothèse|Énoncé vérifiable qui anticipe une relation ou un résultat.|Artifact|Research and evaluation
ImpactAssessment|Évaluation d'impact|Évaluation des conséquences pour les parties ou les systèmes touchés.|Artifact|Governance and assurance
InterfaceSchema|Schéma d'interface|Contrat qui décrit les intrants ou extrants admissibles à une interface.|Artifact|Application design
KnowledgeGraph|Graphe de connaissances|Ensemble structuré d'entités et de relations utilisé comme connaissance.|Artifact|Application design
LanguageModel|Modèle de langage|Modèle qui attribue ou génère des représentations ou des suites de jetons de langue.|Model|Models and data
LearningMethod|Méthode d'apprentissage|Description d'une procédure d'apprentissage, par exemple supervisée, auto-supervisée ou par renforcement.|Artifact|Development and lifecycle
License|Licence|Conditions qui régissent les droits d'utiliser, de modifier ou de distribuer un artefact.|Artifact|Models and data
Limitation|Limite|Borne consignée à l'interprétation ou à la généralisation.|Artifact|Research and evaluation
Measurement|Mesure|Valeur observée d'une métrique pour une activité identifiée.|Artifact|Research and evaluation
MemoryPolicy|Politique de mémoire|Règles de lecture, d'écriture, de conservation ou d'oubli de la mémoire.|g:Policy|Development and lifecycle
MemoryStore|Magasin de mémoire|Magasin persistant ou limité à une session qui conserve l'information disponible d'une étape à l'autre.|Artifact|Application design
Metric|Métrique|Définition d'une mesure, y compris son interprétation.|Artifact|Research and evaluation
Modality|Modalité|Type d'information consommée ou produite, par exemple texte, image, audio ou données de capteurs.|Artifact|Development and lifecycle
Model|Modèle|Artefact de modèle identifié, utilisable pour l'inférence ou l'entraînement; son comportement n'est pas figé par son identifiant.|Artifact|Models and data
ModelCard|Fiche de modèle|Documentation des usages, des limites et des preuves d'évaluation d'un modèle.|Artifact|Models and data
MonitoringRun|Exécution de surveillance|Observation d'un système sur un intervalle précisé.|Occurrence|Operations
MultimodalModel|Modèle multimodal|Modèle qui accepte ou produit plusieurs modalités.|Model|Models and data
Plan|Plan|Séquence ou structure de dépendances proposée pour atteindre un objectif.|Artifact|Application design
PopulationSlice|Tranche de population|Définition d'un sous-ensemble utilisé pour étudier les écarts de performance.|Artifact|Development and lifecycle
PreprocessingRun|Exécution de prétraitement|Exécution de nettoyage, de filtrage ou de transformation des données.|Occurrence|Development and lifecycle
PromptTemplate|Gabarit d'invite|Instructions et contexte paramétrés fournis à un modèle.|Artifact|Application design
Protocol|Protocole|Contrat d'interaction mis en œuvre par des composants qui communiquent.|Artifact|Application design
Publication|Publication|Production de recherche qui communique des méthodes, des résultats ou des données.|Artifact|Research and evaluation
QuantizationScheme|Schéma de quantification|Choix de représentation et de précision servant à comprimer des paramètres numériques.|Artifact|Development and lifecycle
ReplicationStudy|Étude de réplication|Étude qui tente de réévaluer une investigation antérieure.|Study|Research and evaluation
ResearchClaim|Énoncé de recherche|Interprétation reliée à des preuves à l'appui et à une portée.|Artifact|Research and evaluation
ResearchMethod|Méthode de recherche|Description d'une méthode expérimentale, qualitative, observationnelle ou mixte.|Artifact|Development and lifecycle
ResearchQuestion|Question de recherche|Question qu'une étude examine.|Artifact|Research and evaluation
RetentionPolicy|Politique de conservation|Politique qui précise les durées de conservation et les règles de disposition.|g:Policy|Governance and assurance
Retrieval|Récupération|Sélection d'éléments d'un corpus ou d'un index pour un usage en aval.|Occurrence|Operations
RetrievalIndex|Index de récupération|Représentation interrogeable d'un corpus servant à sélectionner des preuves.|Artifact|Application design
RewardFunction|Fonction de récompense|Règle qui attribue un signal de récompense à des états, des actions ou des extrants.|Artifact|Development and lifecycle
RiskScenario|Scénario de risque|Description d'un événement possible et de ses conséquences.|g:Risk|Governance and assurance
Rollback|Retour arrière|Action qui rétablit un état de déploiement choisi antérieurement.|Occurrence|Operations
Runbook|Procédure d'exploitation|Procédure pour exploiter ou rétablir un service.|Artifact|Operations
RuntimeImage|Image d'exécution|Environnement logiciel capturé servant à exécuter une charge de travail.|Artifact|Models and data
ServiceObjective|Objectif de service|Cible de service mesurable sur une fenêtre établie.|Artifact|Operations
SkillExecution|Exécution de compétence|Application observée d'une compétence précise pendant une exécution.|Occurrence|Operations
SkillManifest|Manifeste de compétence|Document qui déclare l'identité, la finalité et l'usage d'un paquet de compétence.|Artifact|Application design
SourceRevision|Révision de source|Révision identifiable du code source.|Artifact|Models and data
Study|Étude|Investigation qui répond à une ou plusieurs questions de recherche.|Occurrence|Research and evaluation
StudyProtocol|Protocole d'étude|Méthodologie, conditions et critères d'analyse planifiés pour une étude.|Artifact|Research and evaluation
SymbolicModel|Modèle symbolique|Modèle qui représente ou raisonne avec des symboles et des règles explicites.|Model|Models and data
TaskSpecification|Spécification de tâche|Définition de la tâche de prédiction, de génération, de décision ou d'interaction.|Artifact|Development and lifecycle
TerminationPolicy|Politique d'arrêt|Règle d'arrêt d'une boucle d'agent, y compris les limites d'étapes ou de budget.|g:Policy|Development and lifecycle
ThreatModel|Modèle de menaces|Représentation des actifs, des frontières de confiance et des menaces plausibles.|Artifact|Governance and assurance
Tokenizer|Segmenteur|Correspondance versionnée entre des représentations d'intrant et des jetons de modèle.|Artifact|Development and lifecycle
Trace|Trace|Enregistrement corrélé des étapes et des événements d'une exécution.|Artifact|Operations
TrainingHarness|Banc d'entraînement|Banc d'exécution qui coordonne l'ajustement du modèle et la capture des points de contrôle.|Harness|Application design
TrainingRun|Exécution d'entraînement|Exécution qui ajuste les paramètres d'un modèle à partir de données.|Occurrence|Operations
Trial|Essai|Exécution individuelle sous une condition expérimentale précisée.|Occurrence|Research and evaluation
UncertaintyEstimate|Estimation d'incertitude|Description de la variation ou de l'incertitude associée à un résultat.|Artifact|Development and lifecycle
"""

# Properties kept. Row: key | label_fr | definition_fr | kind O/D | domain (comma) | range (comma) | rule cfg/obs/org | card
ZIP_PROPS = """
emitsModality|émet la modalité|Désigne une modalité de sortie produite.|O|Model|Modality|cfg|0..n
acceptsModality|accepte la modalité|Désigne une modalité d'entrée prise en charge.|O|Model|Modality|cfg|0..n
addresses|répond à|Désigne la question examinée.|O|Study|ResearchQuestion|cfg|0..n
appliesMethod|applique la méthode|Consigne la procédure d'apprentissage réellement appliquée.|O|TrainingRun|LearningMethod|obs|0..n
hasModelArchitecture|a pour architecture de modèle|Consigne la conception architecturale d'un modèle.|O|Model|ModelArchitecture|cfg|0..1
yields|produit|Désigne un artefact qu'une occurrence a produit.|O|Occurrence|Artifact|obs|0..n
assesses|évalue|Désigne l'artefact évalué.|O|EvaluationRun|Artifact|obs|0..n
classifiesFailure|classe la défaillance|Classe une défaillance opérationnelle observée.|O|Incident|FailureMode|rep|0..n
comparesWith|se compare à|Désigne la condition de référence de la comparaison.|O|ExperimentalCondition|ExperimentalCondition|cfg|0..n
declaresTool|déclare l'outil|Déclare un outil que la compétence est conçue pour utiliser.|O|d:Skill|n:MCPTool,n:APIOperation|cfg|0..n
delegatedTo|déléguée à|Désigne l'agent qui reçoit le travail délégué.|O|Delegation|AgentInstance|obs|0..1
deploys|déploie|Désigne l'artefact ou la version déployée.|O|l:Deployment|Artifact,l:Release|cfg|0..n
evaluatesTask|évalue la tâche|Désigne une tâche couverte par un banc d'essai.|O|Benchmark|TaskSpecification|cfg|0..n
exposes|expose|Désigne un outil exposé par un connecteur.|O|n:Connector|n:MCPTool,n:APIOperation|cfg|0..n
grantee|bénéficiaire|Désigne l'agent, l'instance ou la personne que l'autorisation habilite.|O|ToolGrant|d:Agent,AgentInstance,o:Stakeholder|cfg|0..n
hasLicense|a pour licence|Désigne les conditions d'utilisation applicables.|O|Artifact|License|doc|0..n
hasLimitation|a pour limite|Énonce une borne à l'interprétation.|O|ResearchClaim|Limitation|doc|0..n
hasManifest|a pour manifeste|Désigne le manifeste d'une version de compétence.|O|d:Skill|SkillManifest|cfg|0..n
hasOwner|a pour responsable|Désigne le responsable désigné.|O|Thing|o:Stakeholder,o:Organization|org|0..n
hasParameters|a pour paramètres|Consigne les réglages d'hyperparamètres d'un entraînement.|O|TrainingRun|HyperparameterSet|obs|0..1
hasUncertainty|a pour incertitude|Associe une estimation d'incertitude à une observation.|O|Measurement|UncertaintyEstimate|obs|0..n
implementsProtocol|met en œuvre le protocole|Nomme le contrat de communication d'un connecteur.|O|n:Connector|Protocol|cfg|0..n
inEnvironment|dans l'environnement|Désigne l'environnement d'exécution.|O|Occurrence|Environment|obs|0..n
includes|inclut|Désigne une partie structurelle d'un artefact ou d'une version.|O|Artifact,l:Release|Artifact|cfg|0..n
inputSchema|schéma d'entrée|Décrit le contrat d'entrée d'un outil.|O|n:MCPTool,n:APIOperation|InterfaceSchema|cfg|0..1
instantiates|instancie|Désigne l'agent configuré dont un acteur d'exécution est l'instance.|O|AgentInstance|d:Agent|obs|0..1
metric|métrique|Désigne la définition de la métrique.|O|Measurement|Metric|obs|1
mitigates|atténue|Relie un contrôle au risque qu'il traite.|O|g:Control|RiskScenario|doc|0..n
observedOn|observée sur|Désigne l'occurrence à laquelle la valeur mesurée s'applique.|O|Measurement|Occurrence|obs|1
offersSkill|offre la compétence|Déclare une compétence disponible pour la conception d'un agent.|O|d:Agent|d:Skill|cfg|0..n
onSlice|sur la tranche|Désigne le sous-ensemble de population visé par une mesure.|O|Measurement|PopulationSlice|obs|0..n
outputSchema|schéma de sortie|Décrit le contrat de réponse d'un outil.|O|n:MCPTool,n:APIOperation|InterfaceSchema|cfg|0..1
partOf|fait partie de|Désigne l'exécution ou l'étude englobante.|O|Occurrence|Occurrence|obs|0..1
performedBy|exécutée par|Attribue une occurrence observée à un acteur participant.|O|Occurrence|AgentInstance,o:Stakeholder,o:Organization|obs|0..n
precedes|précède|Déclare une dépendance d'ordre entre des étapes.|O|d:WorkflowStep|d:WorkflowStep|cfg|0..n
pursues|poursuit|Associe la conception d'un agent à un résultat visé.|O|d:Agent|o:BusinessObjective|cfg|0..n
readsContext|lit le contexte|Désigne le contexte présenté lors de l'appel au modèle.|O|ModelCall|ContextSnapshot|obs|0..1
realizes|réalise|Désigne une aptitude mise en œuvre par le sujet.|O|Artifact|Capability|cfg|0..n
replicates|réplique|Désigne l'étude antérieure qu'on réévalue.|O|ReplicationStudy|Study|obs|0..1
restores|rétablit|Désigne le déploiement antérieur choisi pour le rétablissement.|O|Rollback|l:Deployment|obs|0..1
runsWith|s'exécute avec|Désigne le banc d'exécution utilisé pour cette exécution.|O|Occurrence|Harness|obs|0..n
scopeEnvironment|environnement de portée|Désigne l'environnement où une autorisation s'applique.|O|ToolGrant|Environment|cfg|0..n
splitOf|partition de|Désigne l'ensemble parent d'une partition.|O|DatasetSplit|i:Dataset|cfg|1
supportedBy|appuyé par|Désigne les preuves ou les résultats qui appuient une assertion.|O|Artifact|Artifact|doc|0..n
targets|vise|Désigne l'entité surveillée sur laquelle une alerte a été émise.|O|AnomalyAlert|Thing|obs|0..n
tests|met à l'épreuve|Désigne l'hypothèse examinée.|O|Study|Hypothesis|cfg|0..n
triggeredBy|déclenchée par|Désigne l'occurrence qui a provoqué celle-ci.|O|Occurrence|Occurrence|obs|0..n
underCondition|sous la condition|Désigne le traitement appliqué dans un essai.|O|Trial|ExperimentalCondition|obs|1
underGrant|sous l'autorisation|Désigne l'autorisation invoquée pour un appel.|O|ToolInvocation|ToolGrant|obs|0..1
uses|utilise|Consigne un artefact réellement utilisé par une occurrence.|O|Occurrence|Artifact|obs|0..n
usesBenchmark|utilise le banc d'essai|Désigne la procédure d'évaluation administrée.|O|EvaluationRun|Benchmark|obs|0..n
usesMethod|utilise la méthode|Désigne une méthode de recherche adoptée dans une étude.|O|Study|ResearchMethod|cfg|0..n
usesSkill|utilise la compétence|Désigne la version de compétence réellement exécutée.|O|SkillExecution|d:Skill|obs|0..1
digest|empreinte|Consigne une empreinte de contenu avec l'identifiant de son algorithme.|D|Artifact|xsd:string|obs|0..1
endedAt|terminée à|Consigne l'instant de fin.|D|Occurrence|xsd:dateTime|obs|0..1
outcome|issue|Consigne l'issue d'une occurrence ou d'une décision, par exemple approuvée, refusée ou réussie.|D|Occurrence,DecisionRecord|xsd:string|obs|0..1
seed|graine|Consigne la graine aléatoire d'un essai expérimental.|D|Trial|xsd:integer|obs|0..1
splitRole|rôle de partition|Désigne le rôle expérimental, par exemple entraînement ou test réservé.|D|DatasetSplit|xsd:string|cfg|0..1
startedAt|démarrée à|Consigne l'instant de début.|D|Occurrence|xsd:dateTime|obs|0..1
unit|unité|Nomme l'unité ou l'échelle de mesure.|D|Metric|xsd:string|cfg|0..1
value|valeur|Observation numérique dans l'unité définie par la métrique.|D|Measurement|xsd:decimal|obs|1
version|version|Consigne un identifiant de version propre à la famille d'artefacts.|D|Artifact|xsd:string|cfg|0..1
"""

# What happened to the other terms of the package
ZIP_MERGED = {
 # class: (resolution, reason)
 "Entity": ("organization:Thing", "root of every core class"),
 "Activity": ("Occurrence", "process:Activity already means a business activity in the core"),
 "Actor": ("organization:Stakeholder, organization:Organization, AgentInstance", "people and organisations are core terms; a software actor is an AgentInstance"),
 "Person": ("organization:Stakeholder", "core"), "Organization": ("organization:Organization", "core"),
 "AgentDefinition": ("ai_delivery:Agent", "the configured AgentFlow+ agent (handoff 4.9)"),
 "Skill": ("ai_delivery:Skill", "core"), "Workflow": ("ai_delivery:Workflow", "core"), "WorkflowStep": ("ai_delivery:WorkflowStep", "core"),
 "Tool": ("integration:MCPTool, integration:APIOperation", "core; properties list both as ranges"),
 "Connector": ("integration:Connector", "core"), "Dataset": ("information:Dataset", "core"),
 "Deployment": ("lifecycle:Deployment", "core"), "Release": ("lifecycle:Release", "core"), "WorkflowRun": ("lifecycle:Run", "core"),
 "Policy": ("governance:Policy", "core"), "Control": ("governance:Control", "core"), "Evidence": ("discovery:EvidenceRecord", "core"),
 "Objective": ("organization:BusinessObjective", "core"), "Architecture": ("ModelArchitecture", "ai_delivery:Architecture already means a multi-agent architecture"),
 "Budget": ("Budget (AgentOps)", "defined once, under governance:Control"), "Incident": ("Incident (AgentOps)", "defined once"),
 "Alert": ("AnomalyAlert", "AgentOps term"), "ApprovalDecision": ("DecisionRecord", "AgentOps term: an answer to a request"),
 "PermissionGrant": ("ToolGrant", "AgentOps term, under governance:PermissionRequirement"), "ToolCall": ("ToolInvocation", "AgentOps term"),
 "Inference": ("ModelCall", "AgentOps term"), "RoutingPolicy": ("RouterPolicy", "AgentOps term"),
 # properties
 "dependsOn": ("core dependsOn", "core property with the same local name"), "derivedFrom": ("core derivedFrom", "core"),
 "hasStep": ("core hasStep", "core"), "governedBy": ("core governedBy", "core"), "produces": ("yields", "core produces has other domains and ranges (BusinessObject, Document, Schema); the artifact output of a run is aao:yields"),
 "architecture": ("hasModelArchitecture", "renamed with the class"), "decidesOn": ("dropped", "ApprovalDecision merged into DecisionRecord"),
 "permitsTool": ("grantsTool", "AgentOps term"), "invokes": ("invocationOf", "AgentOps term"), "usesModel": ("calledModel", "AgentOps term"),
}
