<?php
declare(strict_types=1);
require __DIR__.'/application/vendor/autoload.php';
$input = dirname(__DIR__).'/req-003/e002-guards';
$cases = json_decode(file_get_contents($input.'/probe-results.json'), true, 512, JSON_THROW_ON_ERROR)['results'];
$policy = require __DIR__.'/application/tools/architecture/policy.php';
$results=[];$failures=0;
foreach ($cases as $case) {
    $source=file_get_contents($input.'/fixtures/'.$case['id'].'.php');
    if (hash('sha256',$source)!==$case['source_sha256']) { throw new RuntimeException('Original fixture identity changed.'); }
    $a=(new LalaPay\Architecture\ArchitectureScanner($policy))->inspectSource($case['path'],$source);
    $s=(new LalaPay\Standards\StandardsScanner())->inspectSource($case['path'],$source);
    $all=[...$a,...$s];$ok=$case['required_rule']===null ? $all===[] : in_array($case['required_rule'],array_column($all,'rule'),true);
    if (!$ok) { $failures++; }
    $results[]=['id'=>$case['id'],'source_sha256'=>$case['source_sha256'],'expected_rule'=>$case['required_rule'],'architecture'=>$a,'standards'=>$s,'pass'=>$ok];
}
echo json_encode(['cases'=>count($results),'failures'=>$failures,'results'=>$results],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES)."\n";
exit($failures===0?0:1);
