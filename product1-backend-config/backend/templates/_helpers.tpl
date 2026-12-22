{{/* Selector labels — must stay stable, the Deployment selector is immutable */}}
{{- define "product1-backend.selectorLabels" -}}
app: {{ .Values.name }}
{{- end }}

{{/* Common labels */}}
{{- define "product1-backend.labels" -}}
{{ include "product1-backend.selectorLabels" . }}
helm.sh/chart: {{ .Chart.Name }}-{{ .Chart.Version }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}
