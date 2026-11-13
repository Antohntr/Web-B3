# Règles PSScriptAnalyzer appliquées aux scripts générés (tests/test_generator.py).
@{
    Rules = @{
        PSUseCompatibleSyntax = @{ Enable = $true; TargetVersions = @('5.1', '7.0') }
    }
    ExcludeRules = @(
        # Scripts interactifs : l'affichage coloré à l'écran est voulu (le journal CSV garde la trace).
        'PSAvoidUsingWriteHost',
        # Les blocs distants reçoivent leurs valeurs par param() + -ArgumentList (compatible 5.1) ;
        # la règle signale à tort ces variables.
        'PSUseUsingScopeModifierInNewRunspaces',
        # Les paramètres du script (-Force, -CheminSysvol…) sont lus par les fonctions du bloc commun
        # (portée dynamique) ; la règle ne le voit pas.
        'PSReviewUnusedParameter'
    )
}
