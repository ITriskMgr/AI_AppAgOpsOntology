# -*- coding: utf-8 -*-
"""AgentOps terms (AgentFlow+ handoff section 6). Row: key | label_fr | def_en | def_fr | supers | area | source
Prefixes in supers: o organization, p process, d ai_delivery, g governance, i information, n integration, l lifecycle, v discovery.
Unprefixed names are aao classes. Core class names are checked by kg_modules.validate at build time."""

AO_CLASSES = """
ModelProvider|Fournisseur de modèles|A vendor or local runtime that offers language models.|Fournisseur ou environnement local qui offre des modèles de langage.|n:Connector|Application design|code:providers.py
ModelBinding|Liaison de modèle|The choice of a model, with its settings, made for an agent or a task.|Choix d'un modèle, avec ses réglages, fait pour un agent ou une tâche.|Configuration|Application design|code:providers.py
RouterPolicy|Politique de routage|The rules that choose a model tier for a call.|Règles qui choisissent un palier de modèle pour un appel.|g:Policy|Application design|code:routing.py
RouterTier|Palier de routage|A named level of a router policy, such as a cheap tier or a strong tier.|Niveau nommé d'une politique de routage, par exemple un palier économique ou un palier robuste.|Thing|Application design|code:routing.py
AutonomyLevel|Niveau d'autonomie|A step on the scale from observing to acting alone.|Échelon de l'échelle qui va de l'observation à l'action autonome.|Thing|Application design|code:governance.py
ToolGrant|Autorisation d'outil|A permission that lets an agent, an instance or a person use one tool in a scope.|Permission qui autorise un agent, une instance ou une personne à utiliser un outil dans une portée.|g:PermissionRequirement|Application design|code:tools.py
ToolEffectClass|Classe d'effet d'outil|The kind of effect a tool can have on the outside world.|Type d'effet qu'un outil peut avoir sur le monde extérieur.|Thing|Application design|code:tools.py
ArchitectureInteraction|Interaction d'architecture|A declared exchange between two parts of a multi-agent architecture.|Échange déclaré entre deux parties d'une architecture multi-agents.|Thing|Application design|code:architectures.py
AutonomyCeiling|Plafond d'autonomie|The highest autonomy level a scope allows.|Niveau d'autonomie le plus élevé qu'une portée permet.|g:Policy|Governance and assurance|code:governance.py
ApprovalPolicy|Politique d'approbation|The rules that say which actions need a human decision and from whom.|Règles qui précisent quelles actions exigent une décision humaine et de qui.|g:Policy|Governance and assurance|code:policy.py
ReviewerCredential|Titre de réviseur|The proof that a person may decide on a kind of request.|Preuve qu'une personne peut trancher un type de demande.|Thing|Governance and assurance|code:policy.py
IdentityAssurance|Assurance d'identité|How strongly the identity of a decider was established.|Degré de certitude avec lequel l'identité d'un décideur a été établie.|Thing|Governance and assurance|code:policy.py
ModelPolicy|Politique de modèles|The rules on which models may handle which data classifications.|Règles qui précisent quels modèles peuvent traiter quelles classifications de données.|g:Policy|Governance and assurance|code:policy.py
Budget|Budget|A spending limit over a scope and a period.|Limite de dépenses sur une portée et une période.|g:Control|Governance and assurance|code:missions.py
MissionBudget|Budget de mission|The spending limit of one mission.|Limite de dépenses d'une mission.|Budget|Governance and assurance|code:missions.py
EngagementMonthlyBudget|Budget mensuel de mandat|The monthly spending limit of one engagement.|Limite mensuelle de dépenses d'un mandat.|Budget|Governance and assurance|code:engagements.py
RunLimit|Limite d'exécution|A cap on steps, time or retries for a run.|Plafond d'étapes, de temps ou de reprises pour une exécution.|g:Control|Governance and assurance|code:operate.py
WriteRiskLevel|Niveau de risque d'écriture|A rating of how risky a write to an outside system is.|Cote du risque d'une écriture dans un système externe.|Thing|Governance and assurance|code:writepath.py
RiskCriterion|Critère de risque|A test used to rate the risk of a write.|Critère servant à coter le risque d'une écriture.|g:Control|Governance and assurance|code:writepath.py
AuditEntry|Entrée de journal d'audit|A recorded fact about who did what and when, kept for review.|Fait consigné sur qui a fait quoi et quand, conservé pour examen.|v:EvidenceRecord|Governance and assurance|code:governance.py
EmergencyStop|Arrêt d'urgence|A switch that halts all agent activity in a scope.|Interrupteur qui arrête toute activité d'agent dans une portée.|g:Control|Governance and assurance|code:governance.py
Mission|Mission|A unit of agent work with an objective, a plan and a budget, run for one engagement.|Unité de travail d'agent dotée d'un objectif, d'un plan et d'un budget, exécutée pour un mandat.|Occurrence|Operations|code:missions.py
MissionTemplate|Gabarit de mission|A reusable definition from which missions are created.|Définition réutilisable à partir de laquelle des missions sont créées.|Artifact|Operations|code:missions.py
MissionPlan|Plan de mission|One version of the ordered tasks of a mission.|Une version des tâches ordonnées d'une mission.|Plan|Operations|code:missions.py
MissionTask|Tâche de mission|One task in a mission plan.|Une tâche d'un plan de mission.|Thing|Operations|code:missions.py
TaskAttempt|Tentative de tâche|One try at running a task; a failed try can be followed by another.|Une tentative d'exécution d'une tâche; une tentative échouée peut être suivie d'une autre.|Occurrence|Operations|code:missions.py
MissionEvent|Événement de mission|A recorded change in the life of a mission.|Changement consigné dans la vie d'une mission.|Occurrence|Operations|code:missions.py
MissionArtifact|Artefact de mission|A file or result that a mission produced.|Fichier ou résultat produit par une mission.|Artifact|Operations|code:missions.py
StepExecution|Exécution d'étape|The run of one workflow step inside a run.|Exécution d'une étape de flux de travail à l'intérieur d'une exécution.|Occurrence|Operations|code:engine.py
ModelCall|Appel de modèle|One request to a language model, with its token use and cost.|Une requête à un modèle de langage, avec sa consommation de jetons et son coût.|Occurrence|Operations|code:providers.py
ToolInvocation|Invocation d'outil|One use of a tool during a run.|Un usage d'un outil pendant une exécution.|Occurrence|Operations|code:tools.py
WriteOperation|Opération d'écriture|A change sent to an outside system, with a key that prevents doing it twice.|Modification envoyée à un système externe, avec une clé qui évite de la faire deux fois.|Occurrence|Operations|code:writepath.py
ConnectorReceipt|Accusé du connecteur|The proof returned by an outside system that a write was received.|Preuve renvoyée par un système externe qu'une écriture a été reçue.|v:EvidenceRecord|Operations|code:writepath.py
HumanDecisionRequest|Demande de décision humaine|A request that asks a person to approve, refuse or answer.|Demande qui prie une personne d'approuver, de refuser ou de répondre.|Occurrence|Operations|code:operate.py
DecisionRecord|Enregistrement de décision|The answer a person gave to a request, with the role and the identity assurance.|Réponse qu'une personne a donnée à une demande, avec son rôle et l'assurance d'identité.|v:EvidenceRecord|Operations|code:operate.py
BudgetReservation|Réservation de budget|An amount held back from a budget before the work is done.|Montant retenu sur un budget avant l'exécution du travail.|Occurrence|Operations|code:missions.py
CostState|État de coût|How firm the cost figure of a call is.|Degré de fermeté du coût d'un appel.|Thing|Operations|code:providers.py
Trigger|Déclencheur|A schedule or event that starts a workflow.|Calendrier ou événement qui démarre un flux de travail.|Thing|Operations|code:operate.py
Incident|Incident|An unplanned event that disrupted or could have disrupted a run.|Événement imprévu qui a perturbé, ou aurait pu perturber, une exécution.|Occurrence|Operations|code:operate.py
AnomalyAlert|Alerte d'anomalie|A warning raised when behaviour departs from what is expected.|Avertissement émis quand un comportement s'écarte de l'attendu.|Occurrence|Operations|code:operate.py
DriftCheck|Contrôle de dérive|A check that compares current behaviour with a baseline.|Contrôle qui compare le comportement actuel à une référence.|Occurrence|Operations|code:operate.py
MemoryEntry|Entrée de mémoire|One item kept in an agent's memory.|Un élément conservé dans la mémoire d'un agent.|Artifact|Operations|code:operate.py
LearningCandidate|Candidat d'apprentissage|A proposed lesson that waits for review before it joins memory.|Leçon proposée qui attend une revue avant d'entrer en mémoire.|Artifact|Operations|code:operate.py
SourceRevocation|Révocation de source|The withdrawal of a source, so that what came from it must be reviewed.|Retrait d'une source, de sorte que ce qui en provient doit être revu.|Occurrence|Operations|code:operate.py
"""

AO_INDIVIDUALS = """
A0|A0 Observe|A0 Observer|Observe only; no output reaches the outside.|Observation seulement; aucun résultat ne sort.|AutonomyLevel|A0 Observe
A1|A1 Inform|A1 Informer|Reports findings to a person.|Communique ses constats à une personne.|AutonomyLevel|A1 Inform
A2|A2 Recommend|A2 Recommander|Proposes actions for a person to take.|Propose des actions à accomplir par une personne.|AutonomyLevel|A2 Recommend
A3|A3 Prepare|A3 Préparer|Prepares actions ready to run after approval.|Prépare des actions prêtes à s'exécuter après approbation.|AutonomyLevel|A3 Prepare
A4|A4 Bounded Execute|A4 Exécuter dans des limites|Acts alone inside set bounds.|Agit seul à l'intérieur de limites fixées.|AutonomyLevel|A4 Bounded Execute
A5|A5 Autonomous|A5 Autonome|Acts alone, with after-the-fact review.|Agit seul, avec revue a posteriori.|AutonomyLevel|A5 Autonomous
ReadOnly|read-only|lecture seule|The tool reads and changes nothing.|L'outil lit et ne change rien.|ToolEffectClass|read-only
ExternallyMutating|externally-mutating|modifie l'extérieur|The tool changes a system outside AgentFlow+.|L'outil modifie un système extérieur à AgentFlow+.|ToolEffectClass|externally-mutating
Destructive|destructive|destructif|The tool deletes or cannot be undone.|L'outil supprime ou n'est pas réversible.|ToolEffectClass|destructive
UnknownEffect|unknown|inconnu|The effect of the tool is not known.|L'effet de l'outil n'est pas connu.|ToolEffectClass|unknown
Simulated|simulated|simulée|The identity was not checked; a test value.|L'identité n'a pas été vérifiée; valeur d'essai.|IdentityAssurance|simulated
LocalAttribution|local-attribution|attribution locale|The identity comes from the local user session.|L'identité provient de la session de l'utilisateur local.|IdentityAssurance|local-attribution
Authenticated|authenticated|authentifiée|The identity was proven by a sign-in.|L'identité a été établie par une ouverture de session.|IdentityAssurance|authenticated
CostFree|free|gratuit|No charge applies.|Aucun frais ne s'applique.|CostState|free
CostEstimated|estimated|estimé|The cost is an estimate.|Le coût est une estimation.|CostState|estimated
CostReserved|reserved|réservé|The amount is held in a reservation.|Le montant est retenu dans une réservation.|CostState|reserved
CostUnknown|unknown|inconnu|The cost is not known.|Le coût n'est pas connu.|CostState|unknown
RiskLow|low|faible|Low risk.|Risque faible.|WriteRiskLevel|low
RiskMedium|medium|moyen|Medium risk.|Risque moyen.|WriteRiskLevel|medium
RiskHigh|high|élevé|High risk.|Risque élevé.|WriteRiskLevel|high
"""

# Object properties. key | label_fr | def_en | def_fr | domain(s) | range(s) | review rule | cardinality
AO_OPROPS = """
boundToModel|lié au modèle|Links a thing to the model binding it uses.|Relie un élément à la liaison de modèle qu'il utilise.|d:Agent,Mission|ModelBinding|cfg|0..n
bindsModel|lie le modèle|Links a model binding to the model it selects.|Relie une liaison de modèle au modèle qu'elle choisit.|ModelBinding|Model|cfg|0..1
offeredBy|offert par|Links a model to the provider that offers it.|Relie un modèle au fournisseur qui l'offre.|Model|ModelProvider|cfg|0..1
routedBy|acheminé par|Links a binding to the router policy that chooses its model.|Relie une liaison à la politique de routage qui choisit son modèle.|ModelBinding|RouterPolicy|cfg|0..1
hasTier|a pour palier|Links a router policy to a tier.|Relie une politique de routage à un palier.|RouterPolicy|RouterTier|cfg|0..n
hasAutonomyLevel|a pour niveau d'autonomie|Links an agent to its autonomy level.|Relie un agent à son niveau d'autonomie.|d:Agent,AgentInstance|AutonomyLevel|cfg|0..1
cappedBy|plafonné par|Links a scope to the autonomy ceiling that limits it.|Relie une portée au plafond d'autonomie qui la limite.|o:Engagement,d:Agent|AutonomyCeiling|cfg|0..1
grantsTool|accorde l'outil|Links a tool grant to the tool it permits.|Relie une autorisation d'outil à l'outil qu'elle permet.|ToolGrant|n:MCPTool,n:APIOperation|cfg|0..n
holdsGrant|détient l'autorisation|Links an agent or person to a tool grant.|Relie un agent ou une personne à une autorisation d'outil.|d:Agent,AgentInstance,o:Stakeholder|ToolGrant|cfg|0..n
hasEffectClass|a pour classe d'effet|Links a tool to its effect class.|Relie un outil à sa classe d'effet.|n:MCPTool,n:APIOperation|ToolEffectClass|cfg|0..1
approvedForClassification|approuvé pour la classification|Links a model policy to a data classification the model may handle.|Relie une politique de modèles à une classification de données que le modèle peut traiter.|ModelPolicy|i:DataClassification|cfg|0..n
scopedToEngagement|rattaché au mandat|Links an operational record to the one engagement it belongs to.|Relie un enregistrement opérationnel au seul mandat auquel il appartient.|Mission,Budget,Incident,ToolGrant|o:Engagement|org|1
instantiatesTemplate|instancie le gabarit|Links a mission to the template it came from.|Relie une mission au gabarit dont elle provient.|Mission|MissionTemplate|obs|0..1
hasPlanVersion|a pour version de plan|Links a mission to one of its plan versions.|Relie une mission à l'une de ses versions de plan.|Mission|MissionPlan|obs|0..n
plansTask|planifie la tâche|Links a plan to a task it contains.|Relie un plan à une tâche qu'il contient.|MissionPlan|MissionTask|obs|0..n
taskDependsOnTask|tâche dépend de la tâche|Says that a task cannot start before another task has finished.|Indique qu'une tâche ne peut commencer avant la fin d'une autre.|MissionTask|MissionTask|obs|0..n
attemptOf|tentative de|Links an attempt to the task it tries.|Relie une tentative à la tâche qu'elle essaie.|TaskAttempt|MissionTask|obs|1
executedAsRun|exécutée comme exécution|Links an attempt to the run that carried it out.|Relie une tentative à l'exécution qui l'a réalisée.|TaskAttempt|l:Run|obs|0..1
hasStepExecution|a pour exécution d'étape|Links a run to one of its step executions.|Relie une exécution à l'une de ses exécutions d'étape.|l:Run|StepExecution|obs|0..n
executesStep|exécute l'étape|Links a step execution to the workflow step it runs.|Relie une exécution d'étape à l'étape de flux qu'elle exécute.|StepExecution|d:WorkflowStep|obs|1
observedModelCall|appel de modèle observé|Links a step execution to a model call made during it.|Relie une exécution d'étape à un appel de modèle fait pendant celle-ci.|StepExecution|ModelCall|obs|0..n
calledModel|a appelé le modèle|Links a model call to the model that answered it.|Relie un appel de modèle au modèle qui y a répondu.|ModelCall|Model|obs|1
invocationOf|invocation de|Links a tool invocation to the tool used.|Relie une invocation d'outil à l'outil utilisé.|ToolInvocation|n:MCPTool,n:APIOperation|obs|1
performedInvocation|a effectué l'invocation|Links a step execution to a tool invocation made during it.|Relie une exécution d'étape à une invocation d'outil faite pendant celle-ci.|StepExecution|ToolInvocation|obs|0..n
recordsWrite|consigne l'écriture|Links a tool invocation to the write operation it caused.|Relie une invocation d'outil à l'opération d'écriture qu'elle a causée.|ToolInvocation|WriteOperation|obs|0..n
authorizedBy|autorisée par|Links a write operation or a tool invocation to the decision that allowed it.|Relie une opération d'écriture ou une invocation d'outil à la décision qui l'a permise.|WriteOperation,ToolInvocation|DecisionRecord|obs|0..n
settledByReceipt|réglée par l'accusé|Links a write operation to the connector receipt that closes it.|Relie une opération d'écriture à l'accusé du connecteur qui la clôt.|WriteOperation|ConnectorReceipt|obs|0..1
classifiedRisk|risque coté|Links a write operation to its risk level.|Relie une opération d'écriture à son niveau de risque.|WriteOperation|WriteRiskLevel|obs|0..1
raisedRequest|a soulevé la demande|Links a step execution to a human decision request it raised.|Relie une exécution d'étape à une demande de décision humaine qu'elle a soulevée.|StepExecution|HumanDecisionRequest|obs|0..n
answeredBy|a reçu réponse de|Links a request to the decision record that answers it.|Relie une demande à l'enregistrement de décision qui y répond.|HumanDecisionRequest|DecisionRecord|obs|0..n
decidedBy|décidé par|Links a decision record to the person who decided.|Relie un enregistrement de décision à la personne qui a décidé.|DecisionRecord|o:Stakeholder|obs|1
decidedInRole|décidé dans le rôle|Links a decision record to the role in which the person decided.|Relie un enregistrement de décision au rôle dans lequel la personne a décidé.|DecisionRecord|o:Role|obs|0..1
withAssurance|avec assurance|Links a decision record to the identity assurance it carries.|Relie un enregistrement de décision à l'assurance d'identité qu'il porte.|DecisionRecord|IdentityAssurance|obs|1
reservedFor|réservé pour|Links a budget reservation to the call or task it was held for.|Relie une réservation de budget à l'appel ou à la tâche pour lesquels elle a été retenue.|BudgetReservation|ModelCall,TaskAttempt|obs|0..n
drawsOnBudget|puise dans le budget|Links a reservation or call to the budget it draws on.|Relie une réservation ou un appel au budget dans lequel il puise.|BudgetReservation,ModelCall|Budget|obs|0..1
hasCostState|a pour état de coût|Links a model call to the firmness of its cost.|Relie un appel de modèle à la fermeté de son coût.|ModelCall|CostState|obs|0..1
startsWorkflow|démarre le flux|Links a trigger to the workflow it starts.|Relie un déclencheur au flux de travail qu'il démarre.|Trigger|d:Workflow|cfg|0..n
incidentAbout|incident au sujet de|Links an incident to the thing it concerns.|Relie un incident à l'élément qu'il concerne.|Incident|Thing|obs|0..n
rootCause|cause première|Links an incident to its root cause.|Relie un incident à sa cause première.|Incident|Thing|obs|0..n
informedBy|éclairée par|Links a learning candidate to the evidence behind it.|Relie un candidat d'apprentissage aux preuves qui le fondent.|LearningCandidate|v:EvidenceRecord|obs|0..n
decidableByRole|décidable par le rôle|Names a role that may decide a kind of request.|Désigne un rôle qui peut trancher un type de demande.|ApprovalPolicy,HumanDecisionRequest|o:Role|cfg|0..n
holdsCredential|détient le titre|Links a person to a reviewer credential.|Relie une personne à un titre de réviseur.|o:Stakeholder|ReviewerCredential|cfg|0..n
credentialForRole|titre pour le rôle|Links a reviewer credential to the role it qualifies for.|Relie un titre de réviseur au rôle auquel il habilite.|ReviewerCredential|o:Role|cfg|0..n
approvesProvider|approuve le fournisseur|Links a model policy to a model provider it allows.|Relie une politique de modèles à un fournisseur de modèles qu'elle permet.|ModelPolicy|ModelProvider|cfg|0..n
appliedAutonomy|autonomie appliquée|Records the autonomy level that applied to a step execution.|Consigne le niveau d'autonomie qui s'est appliqué à une exécution d'étape.|StepExecution|AutonomyLevel|obs|0..1
imposedBy|imposée par|Names what set the applied autonomy: the agent, the node, the workflow or the global setting.|Désigne ce qui a fixé l'autonomie appliquée : l'agent, le nœud, le flux de travail ou le réglage global.|StepExecution|d:Agent,d:WorkflowStep,d:Workflow,AutonomyCeiling|obs|0..1
viaTier|par le palier|Links a model call to the router tier that served it.|Relie un appel de modèle au palier de routage qui l'a servi.|ModelCall|RouterTier|obs|0..1
failoverOf|reprise de|Links a model call to the earlier call whose failure it replaced.|Relie un appel de modèle à l'appel antérieur dont il a pris la relève après un échec.|ModelCall|ModelCall|obs|0..1
revokesSource|révoque la source|Links a source revocation to the source withdrawn.|Relie une révocation de source à la source retirée.|SourceRevocation|i:Document|obs|1
"""

# Datatype properties. key | label_fr | def_en | def_fr | domain(s) | xsd range | rule
AO_DPROPS = """
payloadHash|empreinte de la charge utile|A hash of the data sent or approved.|Empreinte des données envoyées ou approuvées.|WriteOperation,ToolInvocation,DecisionRecord|xsd:string|obs
outputHash|empreinte du résultat|A hash of the result returned.|Empreinte du résultat renvoyé.|ToolInvocation,ModelCall|xsd:string|obs
inputHash|empreinte de l'intrant|A hash of the input given.|Empreinte de l'intrant fourni.|ToolInvocation,ModelCall,StepExecution|xsd:string|obs
idempotencyKey|clé d'idempotence|A key that lets a write be sent again without doing it twice.|Clé qui permet de renvoyer une écriture sans la faire deux fois.|WriteOperation|xsd:string|obs
correlationId|identifiant de corrélation|An identifier that ties related records together.|Identifiant qui relie des enregistrements apparentés.|Occurrence|xsd:string|obs
fenceToken|jeton d'exclusion|A number that stops an older worker from overwriting newer work.|Nombre qui empêche un exécutant plus ancien d'écraser un travail plus récent.|TaskAttempt|xsd:integer|obs
attemptNumber|numéro de tentative|The position of an attempt among the tries of a task.|Rang d'une tentative parmi les essais d'une tâche.|TaskAttempt|xsd:integer|obs
planVersion|version du plan|The version number of a mission plan.|Numéro de version d'un plan de mission.|MissionPlan|xsd:integer|obs
revision|révision|A revision counter of a record.|Compteur de révisions d'un enregistrement.|Thing|xsd:integer|obs
leaseUntil|bail jusqu'à|The time until which a worker holds an attempt.|Moment jusqu'auquel un exécutant détient une tentative.|TaskAttempt|xsd:dateTime|obs
decidedAt|décidé à|The time a decision was given.|Moment où une décision a été rendue.|DecisionRecord|xsd:dateTime|obs
expiresAt|expire à|The time after which a request or grant no longer applies.|Moment après lequel une demande ou une autorisation ne s'applique plus.|HumanDecisionRequest,ToolGrant,MemoryEntry|xsd:dateTime|obs
inputTokens|jetons d'entrée|The number of input tokens of a model call.|Nombre de jetons d'entrée d'un appel de modèle.|ModelCall|xsd:integer|obs
outputTokens|jetons de sortie|The number of output tokens of a model call.|Nombre de jetons de sortie d'un appel de modèle.|ModelCall|xsd:integer|obs
reasoningTokens|jetons de raisonnement|The number of reasoning tokens of a model call.|Nombre de jetons de raisonnement d'un appel de modèle.|ModelCall|xsd:integer|obs
estimatedMaxCost|coût maximal estimé|The most a call or reservation is expected to cost.|Maximum que devrait coûter un appel ou une réservation.|BudgetReservation,ModelCall|xsd:decimal|obs
actualCost|coût réel|The cost that was in fact charged.|Coût effectivement facturé.|ModelCall|xsd:decimal|obs
currency|devise|The currency of a cost or budget figure.|Devise d'un coût ou d'un budget.|Budget,ModelCall,BudgetReservation|xsd:string|cfg
priceRevision|révision des prix|The version of the price list used.|Version de la liste de prix utilisée.|ModelCall|xsd:string|obs
modelId|identifiant du modèle|The identifier a provider gives a model.|Identifiant qu'un fournisseur donne à un modèle.|Model|xsd:string|cfg
providerId|identifiant du fournisseur|The identifier of a model provider.|Identifiant d'un fournisseur de modèles.|ModelProvider|xsd:string|cfg
taskState|état de la tâche|The state of a task or attempt, such as pending, running, failed or done.|État d'une tâche ou d'une tentative, par exemple en attente, en cours, échouée ou terminée.|MissionTask,TaskAttempt|xsd:string|obs
missionStatus|statut de la mission|The status of a mission.|Statut d'une mission.|Mission|xsd:string|obs
operationState|état de l'opération|The state of a write operation.|État d'une opération d'écriture.|WriteOperation|xsd:string|obs
errorClass|classe d'erreur|The class of an error, for example transient or permanent.|Classe d'une erreur, par exemple transitoire ou permanente.|TaskAttempt,ToolInvocation|xsd:string|obs
executorKind|genre d'exécutant|The kind of worker that runs or ran a task or step.|Genre d'exécutant qui réalise ou a réalisé une tâche ou une étape.|MissionTask,StepExecution|xsd:string|obs
effectKind|genre d'effet|The kind of effect a task or a write has.|Genre d'effet d'une tâche ou d'une écriture.|MissionTask,WriteOperation|xsd:string|obs
retryClass|classe de reprise|How a failed step may be retried.|Manière dont une étape échouée peut être reprise.|MissionTask,TaskAttempt|xsd:string|obs
requestKind|genre de demande|The kind of a human decision request.|Genre d'une demande de décision humaine.|HumanDecisionRequest|xsd:string|obs
requestStatus|statut de la demande|The status of a human decision request.|Statut d'une demande de décision humaine.|HumanDecisionRequest|xsd:string|obs
incidentStatus|statut de l'incident|The status of an incident.|Statut d'un incident.|Incident|xsd:string|obs
missedRunPolicy|politique d'exécution manquée|What a trigger does when a run was missed.|Ce que fait un déclencheur quand une exécution a été manquée.|Trigger|xsd:string|cfg
thinkingMode|mode de réflexion|The reasoning mode requested from a model.|Mode de raisonnement demandé à un modèle.|ModelBinding,ModelCall|xsd:string|cfg
"""
